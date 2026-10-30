import sys
from pathlib import Path
sys.path.append(str(Path.resolve(Path(__file__).resolve().parent / '../../repo Genealogy-scripts/RMpy package')))

import RMpy.common as RMc       # noqa #type: ignore
import os
import subprocess
import shutil

# ===================================================DIV60==
def main():

    RMc.pause_with_message("DANGER be sure this is wanted")

    home_fldr = Path(os.getenv('USERPROFILE'))

    RM_linked_files_root = home_fldr / r"Genealogy\GeneDB\RM_LinkedFiles"
    repo_fldr         = home_fldr / r"dev\Genealogy\repo Grave-Lists"

    # repo_fldr= home_fldr / r"dev\Genealogy\_workarea\test repo"


    # The "C:\Users\rotter\dev\Genealogy\repo Standard-forms-for-genealogy" folder
    # corresponds to github:
    # https://github.com/RichardOtter/Grave-Lists.git


    # To reconstruct local git repo
    # rename any existing repo folder with the name we are using
    # clone the repo from github
    # delete the folders & files that should be gotten from elsewhere on the local disk
    # create the junctions in the repo folder that point to real locations of folders

    # Files in the repo folder (not linked in from other places-
    # \LICENSE
    # \README.md
    # \CONTRIBUTING.md
    # \CONTRIBUTORS.md
    # \.gitignore
    # \.vscrof

    if repo_fldr.exists():
         RMc.pause_with_message (F"{repo_fldr} already exists, exiting")
         sys.exit(1)

    subprocess.run(["git", "clone",
                    "https://github.com/RichardOtter/Grave-Lists.git", 
                    str(repo_fldr)])


#   REM files
#    (repo_fldr / r"Standard Forms- how to use.md").unlink()
#    subprocess.run(["mklink", r"/H"
#                    , repo_fldr / r"Standard Forms- how to use.md"
#                    , RM_linked_files_root / r"Misc\Data Entry\Standard Forms- how to use.md"]
#                    , shell=True)


#   REM folders

               
    Hausen_fldr = repo_fldr / "Hausen"
    shutil.rmtree(repo_fldr / Hausen_fldr, ignore_errors=True)
    Hausen_fldr.mkdir()
    subprocess.run(["mklink", r"/H"
                    , Hausen_fldr / r"Friedhof Hausen - Grave List.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Main-Spessart\Hausen\Friedhof Hausen - Grave List.txt"]
                    , shell=True)
    subprocess.run(["mklink", r"/H"
                    , Hausen_fldr / r"Friedhof Hausen - General Information.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Main-Spessart\Hausen\Friedhof Hausen - General Information.txt"]
                    , shell=True)

    Waldzell_fldr = repo_fldr / "Waldzell"
    shutil.rmtree(repo_fldr / Waldzell_fldr, ignore_errors=True)
    Waldzell_fldr.mkdir()
    subprocess.run(["mklink", r"/H"
                    , Waldzell_fldr / r"Friedhof Waldzell - Grave List.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Main-Spessart\Waldzell\Friedhof Waldzell - Grave List.txt"]
                    , shell=True)
    subprocess.run(["mklink", r"/H"
                    , Waldzell_fldr / r"Friedhof Waldzell - General Information.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Main-Spessart\Waldzell\Friedhof Waldzell - General Information.txt"]
                    , shell=True)

    Urspringen_fldr = repo_fldr / "Urspringen"
    shutil.rmtree(repo_fldr / Urspringen_fldr, ignore_errors=True)
    Urspringen_fldr.mkdir()
    subprocess.run(["mklink", r"/H"
                    , Urspringen_fldr / r"Friedhof Urspringen - Grave List.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Main-Spessart\Urspringen\Friedhof Urspringen - Grave List.txt"]
                    , shell=True)
    subprocess.run(["mklink", r"/H"
                    , Urspringen_fldr / r"Friedhof Urspringen - General Information.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Main-Spessart\Urspringen\Friedhof Urspringen - General Information.txt"]
                    , shell=True)

    Oberschwarzach_fldr = repo_fldr / "Oberschwarzach"
    shutil.rmtree(repo_fldr / Oberschwarzach_fldr, ignore_errors=True)
    Oberschwarzach_fldr.mkdir()
    subprocess.run(["mklink", r"/H"
                    , Oberschwarzach_fldr / r"Friedhof Oberschwarzach - Grave List.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Schweinfurt\Oberschwarzach\Friedhof Oberschwarzach - Grave List.txt"]
                    , shell=True)
    subprocess.run(["mklink", r"/H"
                    , Oberschwarzach_fldr / r"Friedhof Oberschwarzach - General Information.txt"
                    , RM_linked_files_root / r"Sources\Grave\DE, Bayern, Schweinfurt\Oberschwarzach\Friedhof Oberschwarzach - General Information.txt"]
                    , shell=True)

    Kona_fldr = repo_fldr / "Kealakekua - Kona Hongwanji Mission Cemetery"
    shutil.rmtree(repo_fldr / Kona_fldr, ignore_errors=True)
    Kona_fldr.mkdir()
    subprocess.run(["mklink", r"/H"
                    , Kona_fldr / r"Kona Hongwanji Mission Cemetery - Grave List.txt"
                    , RM_linked_files_root / r"Sources\Grave\USA\Kealakekua - Kona Hongwanji Mission Cemetery\Kona Hongwanji Mission Cemetery - Grave List.txt"]
                    , shell=True)
    subprocess.run(["mklink", r"/H"
                    , Kona_fldr / r"Kona Hongwanji Mission Cemetery - General Information.txt"
                    , RM_linked_files_root / r"Sources\Grave\USA\Kealakekua - Kona Hongwanji Mission Cemetery\Kona Hongwanji Mission Cemetery - General Information.txt"]
                    , shell=True)


    #  check the repo history etc. Confirm OK

    #  move .git folder to 


# ===================================================DIV60==
# Call the "main" function
if __name__ == '__main__':
    main()

# ===================================================DIV60==
