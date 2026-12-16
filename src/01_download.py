import requests
from pathlib import Path
from config import DATA_DIR, YEARS, GEO_API_URL, BAN_URL, BAAC_DATASET_ID

TABLES = ["caract", "lieux", "vehicules", "usagers"]


def download_file(url: str, dest: Path):
    if dest.exists():
        print(f"[OK] Déjà présent : {dest}")
        return
    print(f"[DOWNLOAD] {dest.name} -> {dest}...")
    resp = requests.get(url, stream=True, timeout=120)
    resp.raise_for_status()
    with open(dest, "wb") as f:
        for chunk in resp.iter_content(chunk_size=8192):
            f.write(chunk)


def verify_or_download_baac():
    missing = [
        (year, table)
        for year in YEARS
        for table in TABLES
        if not (DATA_DIR / f"{table}-{year}.csv").exists()
    ]
    if not missing:
        print(f"[OK] Les 12 fichiers BAAC (2023-2025) sont bien présents dans {DATA_DIR}")
        return

    api_url = f"https://www.data.gouv.fr/api/1/datasets/{BAAC_DATASET_ID}/"
    meta = requests.get(api_url, timeout=30).json()
    resources = meta.get("resources", [])

    for year, table in missing:
        matches = [
            r for r in resources
            if str(year) in r["title"].lower()
            and table in r["title"].lower()
            and r["format"].lower() == "csv"
        ]
        if not matches:
            raise FileNotFoundError(f"Fichier introuvable sur data.gouv.fr : {table}-{year}.csv")
        download_file(matches[0]["url"], DATA_DIR / f"{table}-{year}.csv")


def download_enrichment():
    download_file(GEO_API_URL, DATA_DIR / "communes_78.json")
    download_file(BAN_URL, DATA_DIR / "ban_78.csv.gz")


if __name__ == "__main__":
    verify_or_download_baac()
    download_enrichment()
    print("Étape 01 terminée avec succès.")
