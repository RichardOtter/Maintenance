"""Mirror GeneDB folder to a flash drive using robocopy.

robocopy /mir will not change any files in the source folder (left argument).
https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/robocopy
"""
import codecs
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

    log_level = RUN  # RUN or LOG_ONLY

    if log_level == RUN:
        input("This run will run the mirror commands. Press Enter to continue, Ctrl+C to abort...")
    else:
        input("This run will only LOG what would be done. Press Enter to continue...")

    print("Insert NTFS formatted flash drive and determine its drive letter.")
    input("Press Enter once ready...")
    dest_dr = input(
        "Enter the letter (only) of the destination drive. (Any drive is safe): ").strip()

    timestamp = datetime.now().strftime("%Y-%m-%d-%H%M%S")

    log_fldr = Path(f"{dest_dr}:/")
    log_file_path = log_fldr / f"SynchLog-{timestamp}.txt"
    dest_fldr = log_fldr / "MIRROR"

    # src_fldr = Path(os.environ["USERPROFILE"]) / "Genealogy" / "GeneDB"
    src_fldr = Path(os.environ["USERPROFILE"]) / "Test"
    dest_target = dest_fldr / "rotter" / "Genealogy" / "GeneDB"

    rc_common_opt = ["/mir", "/mt", "/z",
                     "/unicode", "/tee", f"/log+:{log_file_path}"]
    rc_opt_longonly = ["/L"] if log_level == LOG_ONLY else []

    # Keep awake until done
    subprocess.run(
        [r"C:\Program Files\PowerToys\PowerToys.Awake.exe", "--use-parent-pid"],
        check=False,
    )

    run_robocopy(
        ["robocopy", str(src_fldr), str(dest_target),
         *rc_opt_longonly, *rc_common_opt, "/xd", ".git"]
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
if __name__ == "__main__":
    main()
