"""Mirror several large folders to the 2TB SSD using robocopy.

robocopy /mir will not change any files in the source folder (left argument).
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/robocopy

Run as admin (needed to read the WindowsImageBackup folder).
"""
import codecs
import ctypes
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

RUN = "RUN"
LOG_ONLY = "LOG_ONLY"

# robocopy /unicode writes raw UTF-16LE; decode it ourselves instead of
# relying on the console to detect it (which fails under ConPTY/VS Code).
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


# ===========================================DIV50==
def main():
    input("TEST FIRST  Press Enter once ready...")

    if not is_admin():
        print("Not running as admin. Relaunching with elevation...")
        relaunch_as_admin()

    timestamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")
    print(timestamp)

    log_level = RUN  # RUN or LOG_ONLY

    if log_level == RUN:
        input("This run will run the mirror commands. Press Enter to continue, Ctrl+C to abort...")
    else:
        input("This run will only LOG what would be done. Press Enter to continue...")

    print("Insert NTFS formatted flash drive and determine its drive letter.")
    input("Press Enter once ready...")
    dest_dr = input(
        "Enter the letter (only) of the destination drive. (Any drive is safe): ").strip()

    log_fldr = Path(f"{dest_dr}:/")
    log_file_path = log_fldr / f"SynchLog-{timestamp}.txt"
    ext_fldr = Path(r"E:\Users Overflow\ROtter external")
    dest_fldr = log_fldr / "MIRROR"

    rc_common_opt = ["/mir", "/mt", "/R:10",
                     "/unicode", "/tee", f"/log+:{log_file_path}"]
    # for very large files
    rc_spec_opt = ["/mir", "/J", "/R:10",
                   "/unicode", "/tee", f"/log+:{log_file_path}"]
    rc_opt_longonly = ["/L"] if log_level == LOG_ONLY else []

    userprofile = Path(os.environ["USERPROFILE"])
    rotter_fldr = dest_fldr / "rotter"

    jobs = [
        (userprofile / "Genealogy", rotter_fldr /
         "Test", rc_common_opt, [".git"])
        #        (userprofile / "Genealogy", rotter_fldr / "Genealogy", rc_common_opt, [".git"]),
        #        (userprofile / "Development", rotter_fldr / "Development", rc_common_opt, [".git"]),
        #        (userprofile / "Documents", rotter_fldr / "Documents", rc_common_opt, [".git"]),
        #        (userprofile / "Finances", rotter_fldr / "Finances", rc_common_opt, []),
        #        (userprofile / "Desktop", rotter_fldr / "Desktop", rc_common_opt, [".git"]),
        #        (userprofile / "Downloads", rotter_fldr / "Downloads", rc_common_opt, []),
        #        (userprofile / "Pictures", rotter_fldr / "Pictures", rc_common_opt, []),
        #        (userprofile / "Music", rotter_fldr / "Music", rc_common_opt, []),
        #        (userprofile / "Test", rotter_fldr / "Test", rc_common_opt, [".git"]),
        #        (ext_fldr / "External Documents", dest_fldr / "External Documents", rc_common_opt, []),
        #        (ext_fldr / "git repos", dest_fldr / "git repos", rc_spec_opt, []),
        #        (Path(r"E:\Shared"), dest_fldr / "Shared", rc_common_opt, []),
        #        (Path(r"F:\WindowsImageBackup"), dest_fldr / "WindowsImageBackup", rc_spec_opt, []),
    ]

    for src, dest, rc_opt, xd_dirs in jobs:
        xd_args = ["/xd", *xd_dirs] if xd_dirs else []
        run_robocopy(
            ["robocopy", str(src), str(dest), *
             rc_opt_longonly, *rc_opt, *xd_args]
        )

    input("Press Enter to exit...")


# ===========================================DIV50==
def run_robocopy(args):
    proc = subprocess.Popen(args, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, bufsize=0)
    decoder = codecs.getincrementaldecoder("utf-16-le")(errors="replace")
    while True:
        chunk = proc.stdout.read(4096)
        if not chunk:
            break
        sys.stdout.write(decoder.decode(chunk))
        sys.stdout.flush()
    proc.wait()
    return proc.returncode


# ===========================================DIV50==
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False


# ===========================================DIV50==
def relaunch_as_admin():
    params = " ".join(f'"{arg}"' for arg in sys.argv)
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, params, None, 1)
    sys.exit()


# ===========================================DIV50==
if __name__ == "__main__":
    main()
