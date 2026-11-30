"""Konfigurasi terpusat untuk pipeline ETL OpenDota Hero Analytics.

Seluruh path, parameter API, kebijakan retry/rate-limit, serta opsi
environment dikelola di modul ini tanpa menyimpan kredensial hardcoded.
"""

from __future__ import annotations

import logging
import os
from pathlib import Path

# Direktori root proyek
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent

# Direktori data
DATA_DIR: Path = PROJECT_ROOT / "data"
RAW_DATA_DIR: Path = DATA_DIR / "raw"
RAW_SNAPSHOTS_DIR: Path = RAW_DATA_DIR / "snapshots"
PROCESSED_DATA_DIR: Path = DATA_DIR / "processed"
WAREHOUSE_SCHEMA_DIR: Path = DATA_DIR / "warehouse"
SCHEMA_SQL_PATH: Path = WAREHOUSE_SCHEMA_DIR / "schema.sql"

# Direktori database SQLite
DATABASE_DIR: Path = PROJECT_ROOT / "database"
DATABASE_PATH: Path = DATABASE_DIR / "warehouse.db"

# Direktori output
OUTPUTS_DIR: Path = PROJECT_ROOT / "outputs"
VISUALIZATIONS_DIR: Path = OUTPUTS_DIR / "visualizations"
REPORTS_DIR: Path = OUTPUTS_DIR / "reports"
LOGS_DIR: Path = OUTPUTS_DIR / "logs"

# File dataset utama
HEROES_RAW_JSON: Path = RAW_DATA_DIR / "heroes_raw.json"
PATCHES_RAW_JSON: Path = RAW_DATA_DIR / "patches_raw.json"
METADATA_RAW_JSON: Path = RAW_DATA_DIR / "api_metadata_raw.json"

HEROES_CLEAN_CSV: Path = PROCESSED_DATA_DIR / "heroes_clean.csv"
HERO_PERFORMANCE_CSV: Path = PROCESSED_DATA_DIR / "hero_performance.csv"
HERO_SNAPSHOT_CSV: Path = PROCESSED_DATA_DIR / "hero_snapshot.csv"
HERO_DAILY_TREND_CSV: Path = PROCESSED_DATA_DIR / "hero_daily_trend.csv"
PATCH_REFERENCE_CSV: Path = PROCESSED_DATA_DIR / "patch_reference.csv"

# Konfigurasi OpenDota Public API
OPENDOTA_BASE_URL: str = os.getenv("OPENDOTA_BASE_URL", "https://api.opendota.com/api")
OPENDOTA_API_KEY: str | None = os.getenv("OPENDOTA_API_KEY")  # Opsional, via env/secret
API_TIMEOUT_SECONDS: int = int(os.getenv("OPENDOTA_TIMEOUT", "30"))
API_MAX_RETRIES: int = int(os.getenv("OPENDOTA_MAX_RETRIES", "3"))
API_BACKOFF_SECONDS: float = float(os.getenv("OPENDOTA_BACKOFF_SECONDS", "2.0"))
API_MIN_REQUEST_INTERVAL: float = float(os.getenv("OPENDOTA_MIN_INTERVAL", "1.2"))

ENDPOINTS: dict[str, str] = {
    "hero_stats": f"{OPENDOTA_BASE_URL}/heroStats",
    "patches": f"{OPENDOTA_BASE_URL}/constants/patch",
    "metadata": f"{OPENDOTA_BASE_URL}/metadata",
}

# Pemetaan kode atribut primer OpenDota ke label standar
PRIMARY_ATTR_MAP: dict[str, str] = {
    "str": "Strength",
    "agi": "Agility",
    "int": "Intelligence",
    "all": "Universal",
}

# Ambang analitik kuadran meta
WIN_RATE_BASELINE_PCT: float = 50.0


def ensure_directories() -> None:
    """Memastikan seluruh struktur folder yang dibutuhkan pipeline tersedia."""
    for directory in (
        RAW_DATA_DIR,
        RAW_SNAPSHOTS_DIR,
        PROCESSED_DATA_DIR,
        WAREHOUSE_SCHEMA_DIR,
        DATABASE_DIR,
        VISUALIZATIONS_DIR,
        REPORTS_DIR,
        LOGS_DIR,
    ):
        directory.mkdir(parents=True, exist_ok=True)


def setup_logging(log_name: str = "etl_pipeline.log") -> logging.Logger:
    """Menginisialisasi logger terstruktur ke konsol dan file log."""
    ensure_directories()
    logger = logging.getLogger("opendota_etl")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(LOGS_DIR / log_name, encoding="utf-8")
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    return logger
