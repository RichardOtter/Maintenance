import os
import shutil
from datetime import datetime
from pathlib import Path
import subprocess
from wakepy import keep     # https://github.com/fohrloop/wakepy/blob/main/README.md
import time
import msvcrt


# ===================================================DIV60==
# Path to Google Drive executable (Drive for desktop)
GOOGLE_DRIVE_EXE = Path(
    r"C:\Program Files\Google\Drive File Stream\135.0.1.0\GoogleDriveFS.exe"
)
GOOGLE_DRIVE_DEST = Path(r"G:\My Drive\BackUp files\daily latest RM")
ONEDRIVE_DEST = Path(os.environ['USERPROFILE']) / \
    r"OneDrive\Documents\BackUp Files\daily latest RM"

_START_TIME = time.monotonic()

# ===================================================DIV60==


def log(message: str) -> None:
    """Print message prefixed with the current time and elapsed time since script start."""
    now = datetime.now().strftime("%H:%M:%S")
    elapsed = time.monotonic() - _START_TIME
    print(f"[{now} | +{elapsed:7.1f}s] {message}")


def main():
    _DEBUG = False

    # Fail fast if the Drive exe path is stale (e.g. after an app update moved it).
    if not check_google_drive_exe_path(GOOGLE_DRIVE_EXE):
        log("[ERROR] Google Drive exe not at expected path.")
        input("Press Enter to exit...")
        return 1

    # Fail fast if Google Drive is not already running.
    if not is_google_drive_running():
        log("[ERROR] Google Drive is not running. Start Google Drive, then try again.")
        input("Press Enter to exit...")
        return 1

    # Timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")

    # Data source locations
    userprofile = os.environ['USERPROFILE']
    gen_root = Path(userprofile) / "Genealogy"
    ext_root = Path(r"E:\Users Overflow\ROtter external")

    production_db_path = gen_root / r"GeneDB\Otter-Saito.rmtree"
    secondary_dbs_fldr_path = gen_root / r"GeneDB" / r"Secondary Trees"

    # Data destination locations
    rootsmagic_backup_folder = Path(
        r"E:\Users Overflow\ROtter external\backup\RootsMagic"
    )

    with keep.running():

        # check for existence of google dest folder
        # may need to restart drive
        log(f"Copying files to {GOOGLE_DRIVE_DEST}")
        shutil.copy(production_db_path, GOOGLE_DRIVE_DEST)
        shutil.copytree(secondary_dbs_fldr_path,
                        GOOGLE_DRIVE_DEST, dirs_exist_ok=True)

        rmbackup_files = list(rootsmagic_backup_folder.glob("*.rmbackup"))
        if not rmbackup_files:
            raise FileNotFoundError(
                f"No .rmbackup files found in {rootsmagic_backup_folder}"
            )
        latest_rmbackup = max(
            rmbackup_files, key=lambda path: path.stat().st_mtime)
        shutil.copy2(latest_rmbackup, GOOGLE_DRIVE_DEST)

        log(f"Copying files to {ONEDRIVE_DEST}")
        shutil.copy(production_db_path, ONEDRIVE_DEST)
        shutil.copytree(secondary_dbs_fldr_path,
                        ONEDRIVE_DEST, dirs_exist_ok=True)
        shutil.copy2(latest_rmbackup, ONEDRIVE_DEST)

        kill_google_drive()
        restart_google_drive(GOOGLE_DRIVE_EXE)
        log("[DONE] Google Drive sync should begin immediately.")

        #   cmd.exe /c "C:\Program Files (x86)\Backblaze\bztransmit.exe" -forcefullfilescan_backup_wait_for_completion
        subprocess.run(
            ["cmd.exe", "/c",
             r'C:\Program Files (x86)\Backblaze\bztransmit.exe',
             '-forcefullfilescan_backup_wait_for_completion'],
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

        timeout_with_break(600)

        # Run A Manually Scheduled Task To Sleep Computer
        subprocess.run([r"schtasks.exe", "/Run", "/TN",
                       r"\RJO\Put computer to sleep"])

        log("DONE")

    return 0


# ---------------------------------------------------------
def timeout_with_break(seconds):
    """Emulate CMD 'timeout /t N' where any keypress interrupts the wait."""
    log(f"Waiting {seconds} seconds... (press any key to continue)")
    end_time = time.time() + seconds

    while time.time() < end_time:
        if msvcrt.kbhit():
            msvcrt.getch()  # clear keypress
            return
        time.sleep(0.1)


# ===================================================DIV60==
def copy_to_drive(src: Path, drive_folder: Path) -> Path:
    """Copy file to Google Drive folder with full diagnostics."""
    if not src.exists():
        raise FileNotFoundError(f"Source file does not exist: {src}")

    if not drive_folder.exists():
        raise FileNotFoundError(
            f"Google Drive folder not found: {drive_folder}")

    dest = drive_folder / src.name
    shutil.copy2(src, dest)
    log(f"[OK] Copied to Drive: {dest}")
    return dest


# ===================================================DIV60==
def kill_google_drive():
    """Terminate Google Drive processes to force a rescan."""
    processes = ["GoogleDriveFS.exe", "GoogleDriveSync.exe"]

    for proc in processes:
        subprocess.run(
            ["taskkill", "/F", "/IM", proc],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    log("[OK] Google Drive processes terminated")


# ===================================================DIV60==
def restart_google_drive(exe_path: Path):
    """Restart Google Drive to force immediate sync."""
    if not exe_path.exists():
        raise FileNotFoundError(
            f"Google Drive executable not found: {exe_path}")

    subprocess.Popen(
        [str(exe_path)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    log("[OK] Google Drive restarted")
    time.sleep(3)  # allow initialization


# ===================================================DIV60==
def check_google_drive_exe_path(exe_path: Path) -> bool:
    """Verify the hardcoded Google Drive exe path still exists.

    The exe lives under a version-numbered subfolder (e.g. 127.0.1.0) that
    changes when Google Drive updates itself, so an app update can silently
    move the exe to a new directory. Detect that case and stop instead of
    failing later with a confusing error.
    """
    if exe_path.exists():
        return True

    versions_root = exe_path.parent.parent
    log(f"[ERROR] Google Drive executable not found: {exe_path}")

    if versions_root.exists():
        candidates = [p for p in versions_root.iterdir() if p.is_dir()]
        if candidates:
            log("Google Drive appears to have updated. Found version folder(s):")
            for candidate in candidates:
                log(f"    {candidate}")
            log("Update GOOGLE_DRIVE_EXE in this script to the new path.")
            return False

    log(f"Could not locate any version folders under: {versions_root}")
    return False


# ===================================================DIV60==
def is_google_drive_running() -> bool:
    """Return True if a Google Drive process is currently running."""
    result = subprocess.run(
        ["tasklist", "/FI", "IMAGENAME eq GoogleDriveFS.exe", "/FO", "CSV", "/NH"],
        capture_output=True,
        text=True,
        check=False,
    )

    output = result.stdout.strip()
    if "GoogleDriveFS.exe" in output:
        return True

    # Fallback for older process name variants.
    result = subprocess.run(
        ["tasklist", "/FI", "IMAGENAME eq GoogleDriveSync.exe", "/FO", "CSV", "/NH"],
        capture_output=True,
        text=True,
        check=False,
    )
    return "GoogleDriveSync.exe" in result.stdout


# ===================================================DIV60==
def prompt_yes_no(message):
    return input(f"{message} (Yy/Nn): ").strip().lower() == 'y'


# ===================================================DIV60==
# Call the "main" function
if __name__ == '__main__':
    main()

# ===================================================DIV60==
