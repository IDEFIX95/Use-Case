from pathlib import Path

ROOT_DIR = Path(r"H:\Documents\2026-2027\Kolly\Projet")
DATA_DIR = Path(r"H:\Documents\2026-2027\Kolly\Projet\Data")

if not ROOT_DIR.exists():
    ROOT_DIR = Path(__file__).resolve().parent.parent
    DATA_DIR = ROOT_DIR / "Data"

DATA_PROCESSED_DIR = ROOT_DIR / "data_processed"
FIGURES_DIR = ROOT_DIR / "reports" / "figures"

for d in [DATA_DIR, DATA_PROCESSED_DIR, FIGURES_DIR]:
    d.mkdir(parents=True, exist_ok=True)

DEPARTEMENT = "78"
YEARS = [2023, 2024, 2025]
RANDOM_STATE = 42

COST_FN = 10000
COST_FP = 500

GEO_API_URL = f"https://geo.api.gouv.fr/departements/{DEPARTEMENT}/communes?fields=code,nom,surface&format=json"
BAN_URL = f"https://adresse.data.gouv.fr/data/ban/adresses/latest/csv/adresses-{DEPARTEMENT}.csv.gz"
BAAC_DATASET_ID = "53698f4ca3a729239d2036df"
