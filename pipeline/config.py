# shared settings for the whole pipeline (fixed in docs/scope.md)
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = DATA / "raw"
CLEAN = DATA / "clean"
DB_PATH = DATA / "electricity.duckdb"
REPORTS = ROOT / "reports"

# bidding zone -> (entsoe-py area name, local time zone)
ZONES = {
    "DE_LU": ("DE_LU", "Europe/Berlin"),
    "ES": ("ES", "Europe/Madrid"),
    "FR": ("FR", "Europe/Paris"),
    "IT_NORD": ("IT_NORD", "Europe/Rome"),
    "PL": ("PL", "Europe/Warsaw"),
    "DK_1": ("DK_1", "Europe/Copenhagen"),
}

FIRST_YEAR = 2019
LAST_YEAR = 2025
YEARS = list(range(FIRST_YEAR, LAST_YEAR + 1))

# ENTSO-E datasets we download
DATASETS = ["prices", "load", "load_forecast", "generation", "wind_solar_forecast"]
