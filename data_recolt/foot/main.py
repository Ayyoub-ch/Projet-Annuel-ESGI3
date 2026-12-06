from pathlib import Path
import subprocess
import sys


def main():
    dossier_scripts = Path(__file__).resolve().parent        # .../data_recolt/foot
    racine_depot = dossier_scripts.parent.parent           # .../Projet-Annuel-ESGI3
    script = dossier_scripts / "fixture_all_direct.py"

    subprocess.run(
        [sys.executable, str(script)],
        cwd=racine_depot,
        check=True,
    )


if __name__ == "__main__":
    main()