import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    ROOT_DIR / "src" / "01_download.py",
    ROOT_DIR / "src" / "02_merge.py",
    ROOT_DIR / "src" / "03_features.py",
    ROOT_DIR / "src" / "04_train.py",
]

if __name__ == "__main__":
    for script in SCRIPTS:
        print(f"\n{'='*60}\nExécution de {script.name}...\n{'='*60}")
        subprocess.run([sys.executable, str(script)], check=True)
    print("\nPipeline complet exécuté avec succès.")
