"""Modul Loading Data Warehouse SQLite (Star Schema).

Membangun database SQLite dari schema.sql, menegakkan foreign keys, melakukan
loading dimensi dan fakta secara idempoten (anti-duplikasi), serta mencatat
log eksekusi ke ETL_EXECUTION_LOG.
"""

from __future__ import annotations

import sqlite3
from datetime import date
from pathlib import Path
from typing import Any

import pandas as pd

from src.config import (
    DATABASE_PATH,
    HERO_DAILY_TREND_CSV,
    HERO_PERFORMANCE_CSV,
    HEROES_CLEAN_CSV,
    PATCH_REFERENCE_CSV,
    SCHEMA_SQL_PATH,
    ensure_directories,
    setup_logging,
)


def init_warehouse(db_path: Path = DATABASE_PATH, schema_path: Path = SCHEMA_SQL_PATH) -> None:
    """Menginisialisasi skema Star Schema pada SQLite Data Warehouse."""
    ensure_directories()
    schema_sql = schema_path.read_text(encoding="utf-8")
    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(schema_sql)
        conn.commit()


def _upsert_dim_hero(conn: sqlite3.Connection, heroes_df: pd.DataFrame) -> dict[int, int]:
    """Memuat atau memperbarui DIM_HERO dan mengembalikan peta hero_id -> hero_key."""
    sql = """
    INSERT INTO DIM_HERO (
        hero_id, hero_internal_name, hero_name, primary_attr_code,
        primary_attribute, attack_type, roles, primary_role, role_count,
        base_health, base_mana, base_armor, move_speed, cm_enabled
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ON CONFLICT(hero_id) DO UPDATE SET
        hero_internal_name = excluded.hero_internal_name,
        hero_name          = excluded.hero_name,
        primary_attr_code  = excluded.primary_attr_code,
        primary_attribute  = excluded.primary_attribute,
        attack_type        = excluded.attack_type,
        roles              = excluded.roles,
        primary_role       = excluded.primary_role,
        role_count         = excluded.role_count,
        base_health        = excluded.base_health,
        base_mana          = excluded.base_mana,
        base_armor         = excluded.base_armor,
        move_speed         = excluded.move_speed,
        cm_enabled         = excluded.cm_enabled;
    """
    records = [
        (
            int(r["hero_id"]),
            str(r["hero_internal_name"]),
            str(r["hero_name"]),
            str(r["primary_attr_code"]),
            str(r["primary_attribute"]),
            str(r["attack_type"]),
            str(r["roles"]),
            str(r["primary_role"]),
            int(r["role_count"]),
            float(r["base_health"]),
            float(r["base_mana"]),
            float(r["base_armor"]),
            int(r["move_speed"]),
            int(r["cm_enabled"]),
        )
        for _, r in heroes_df.iterrows()
    ]
    conn.executemany(sql, records)

    rows = conn.execute("SELECT hero_id, hero_key FROM DIM_HERO").fetchall()
    return {int(hid): int(hkey) for hid, hkey in rows}


def _upsert_dim_time(conn: sqlite3.Connection, snapshot_date_str: str) -> int:
    """Memuat baris kalender ke DIM_TIME dan mengembalikan time_key (YYYYMMDD)."""
    dt = date.fromisoformat(snapshot_date_str)
    time_key = int(dt.strftime("%Y%m%d"))
    quarter = ((dt.month - 1) // 3) + 1
    day_of_week = dt.strftime("%A")

    conn.execute(
        """
        INSERT INTO DIM_TIME (time_key, snapshot_date, day, month, year, day_of_week, quarter)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(time_key) DO UPDATE SET
            snapshot_date = excluded.snapshot_date,
            day           = excluded.day,
            month         = excluded.month,
            year          = excluded.year,
            day_of_week   = excluded.day_of_week,
            quarter       = excluded.quarter;
        """,
        (time_key, snapshot_date_str, dt.day, dt.month, dt.year, day_of_week, quarter),
    )
    return time_key


def _upsert_dim_patch(conn: sqlite3.Connection, patch_df: pd.DataFrame) -> dict[str, int]:
    """Memuat referensi patch ke DIM_PATCH dan mengembalikan peta patch_version -> patch_key."""
    sql = """
    INSERT INTO DIM_PATCH (patch_id, patch_version, patch_date)
    VALUES (?, ?, ?)
    ON CONFLICT(patch_id) DO UPDATE SET
        patch_version = excluded.patch_version,
        patch_date    = excluded.patch_date;
    """
    records = [
        (int(r["patch_id"]), str(r["patch_version"]), str(r["patch_date"]))
        for _, r in patch_df.iterrows()
    ]
    conn.executemany(sql, records)

    rows = conn.execute("SELECT patch_version, patch_key FROM DIM_PATCH").fetchall()
    return {str(ver): int(pkey) for ver, pkey in rows}


def _upsert_fact_performance(
    conn: sqlite3.Connection,
    perf_df: pd.DataFrame,
    hero_key_map: dict[int, int],
    time_key: int,
    patch_key_map: dict[str, int],
) -> int:
    """Memuat FACT_HERO_PERFORMANCE secara idempoten (UNIQUE hero_key, time_key, patch_key)."""
    sql = """
    INSERT INTO FACT_HERO_PERFORMANCE (
        hero_key, time_key, patch_key,
        pick_count, win_count, loss_count, win_rate, pick_rate,
        pro_pick_count, pro_win_count, pro_ban_count, pro_win_rate,
        turbo_pick_count, turbo_win_count,
        effectiveness_score, meta_quadrant, extracted_at_utc
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ON CONFLICT(hero_key, time_key, patch_key) DO UPDATE SET
        pick_count          = excluded.pick_count,
        win_count           = excluded.win_count,
        loss_count          = excluded.loss_count,
        win_rate            = excluded.win_rate,
        pick_rate           = excluded.pick_rate,
        pro_pick_count      = excluded.pro_pick_count,
        pro_win_count       = excluded.pro_win_count,
        pro_ban_count       = excluded.pro_ban_count,
        pro_win_rate        = excluded.pro_win_rate,
        turbo_pick_count    = excluded.turbo_pick_count,
        turbo_win_count     = excluded.turbo_win_count,
        effectiveness_score = excluded.effectiveness_score,
        meta_quadrant       = excluded.meta_quadrant,
        extracted_at_utc    = excluded.extracted_at_utc;
    """
    records = []
    for _, r in perf_df.iterrows():
        hkey = hero_key_map[int(r["hero_id"])]
        pkey = patch_key_map[str(r["patch_version"])]
        pro_wr = None if pd.isna(r["pro_win_rate"]) else float(r["pro_win_rate"])
        records.append(
            (
                hkey,
                time_key,
                pkey,
                int(r["pick_count"]),
                int(r["win_count"]),
                int(r["loss_count"]),
                float(r["win_rate"]),
                float(r["pick_rate"]),
                int(r["pro_pick_count"]),
                int(r["pro_win_count"]),
                int(r["pro_ban_count"]),
                pro_wr,
                int(r["turbo_pick_count"]),
                int(r["turbo_win_count"]),
                float(r["effectiveness_score"]),
                str(r["meta_quadrant"]),
                str(r["extracted_at_utc"]),
            )
        )
    conn.executemany(sql, records)
    return len(records)


def _upsert_fact_daily_trend(
    conn: sqlite3.Connection,
    trend_df: pd.DataFrame,
    hero_key_map: dict[int, int],
    time_key: int,
    patch_key_map: dict[str, int],
) -> int:
    """Memuat tren harian 7-hari bawaan API ke FACT_HERO_DAILY_TREND secara idempoten."""
    if trend_df.empty:
        return 0

    sql = """
    INSERT INTO FACT_HERO_DAILY_TREND (
        hero_key, snapshot_time_key, patch_key,
        day_offset, trend_date, daily_pick_count, daily_win_count,
        daily_win_rate, is_partial_day
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ON CONFLICT(hero_key, snapshot_time_key, day_offset) DO UPDATE SET
        patch_key        = excluded.patch_key,
        trend_date       = excluded.trend_date,
        daily_pick_count = excluded.daily_pick_count,
        daily_win_count  = excluded.daily_win_count,
        daily_win_rate   = excluded.daily_win_rate,
        is_partial_day   = excluded.is_partial_day;
    """
    records = [
        (
            hero_key_map[int(r["hero_id"])],
            time_key,
            patch_key_map[str(r["patch_version"])],
            int(r["day_offset"]),
            str(r["trend_date"]),
            int(r["daily_pick_count"]),
            int(r["daily_win_count"]),
            float(r["daily_win_rate"]),
            int(r["is_partial_day"]),
        )
        for _, r in trend_df.iterrows()
    ]
    conn.executemany(sql, records)
    return len(records)


def load_warehouse(
    heroes_clean: pd.DataFrame | None = None,
    hero_performance: pd.DataFrame | None = None,
    patch_reference: pd.DataFrame | None = None,
    hero_daily_trend: pd.DataFrame | None = None,
    db_path: Path = DATABASE_PATH,
    schema_path: Path = SCHEMA_SQL_PATH,
) -> dict[str, Any]:
    """Menjalankan proses loading lengkap ke SQLite Data Warehouse."""
    logger = setup_logging()
    logger.info("=== MULAI LOADING DATA WAREHOUSE (%s) ===", db_path)

    if heroes_clean is None:
        heroes_clean = pd.read_csv(HEROES_CLEAN_CSV)
    if hero_performance is None:
        hero_performance = pd.read_csv(HERO_PERFORMANCE_CSV)
    if patch_reference is None:
        patch_reference = pd.read_csv(PATCH_REFERENCE_CSV)
    if hero_daily_trend is None:
        hero_daily_trend = (
            pd.read_csv(HERO_DAILY_TREND_CSV)
            if HERO_DAILY_TREND_CSV.exists()
            else pd.DataFrame()
        )

    init_warehouse(db_path=db_path, schema_path=schema_path)

    snapshot_date = str(hero_performance["snapshot_date"].iloc[0])
    extracted_at_utc = str(hero_performance["extracted_at_utc"].iloc[0])
    active_patch_version = str(hero_performance["patch_version"].iloc[0])

    with sqlite3.connect(db_path) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")

        hero_key_map = _upsert_dim_hero(conn, heroes_clean)
        time_key = _upsert_dim_time(conn, snapshot_date)
        patch_key_map = _upsert_dim_patch(conn, patch_reference)

        perf_loaded = _upsert_fact_performance(
            conn, hero_performance, hero_key_map, time_key, patch_key_map
        )
        trend_loaded = _upsert_fact_daily_trend(
            conn, hero_daily_trend, hero_key_map, time_key, patch_key_map
        )

        # Catat log eksekusi pipeline
        conn.execute(
            """
            INSERT INTO ETL_EXECUTION_LOG (
                run_timestamp_utc, snapshot_date, active_patch,
                heroes_extracted, heroes_loaded, trend_rows_loaded, status, notes
            ) VALUES (?, ?, ?, ?, ?, ?, 'SUCCESS', ?);
            """,
            (
                extracted_at_utc,
                snapshot_date,
                active_patch_version,
                len(heroes_clean),
                perf_loaded,
                trend_loaded,
                "Idempotent Star Schema load completed cleanly.",
            ),
        )

        # Pemeriksaan integritas foreign key SQLite
        fk_violations = conn.execute("PRAGMA foreign_key_check;").fetchall()
        if fk_violations:
            raise sqlite3.IntegrityError(f"Pelanggaran foreign key terdeteksi: {fk_violations}")

        table_counts = {}
        for tbl in (
            "DIM_HERO",
            "DIM_TIME",
            "DIM_PATCH",
            "FACT_HERO_PERFORMANCE",
            "FACT_HERO_DAILY_TREND",
            "ETL_EXECUTION_LOG",
        ):
            table_counts[tbl] = int(conn.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0])

        conn.commit()

    logger.info("Loading Data Warehouse BERHASIL | table_counts=%s", table_counts)
    return {
        "database_path": str(db_path),
        "snapshot_date": snapshot_date,
        "time_key": time_key,
        "active_patch_version": active_patch_version,
        "perf_rows_upserted": perf_loaded,
        "trend_rows_upserted": trend_loaded,
        "table_counts": table_counts,
        "foreign_key_violations": 0,
    }


if __name__ == "__main__":
    summary = load_warehouse()
    print("Warehouse load summary:", summary)
