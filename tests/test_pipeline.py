"""Automated Test Suite untuk OpenDota Hero Analytics ETL & Data Warehouse.

Menguji:
1. Rumus perhitungan win rate (termasuk penanganan pembagian dengan nol).
2. Normalisasi nama hero dan klasifikasi 4 kuadran meta.
3. Validasi dataset aktual hasil cleaning & transformasi.
4. Integritas SQLite Data Warehouse (tabel dimensi, fakta, foreign key, dan view).
5. Idempotensi pipeline (eksekusi ulang tidak menciptakan duplikasi baris).
6. Validitas struktur YAML workflow GitHub Actions (.github/workflows/etl.yml).
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd
import pytest
import yaml

from src.config import (
    DATABASE_PATH,
    HERO_DAILY_TREND_CSV,
    HERO_PERFORMANCE_CSV,
    HERO_SNAPSHOT_CSV,
    HEROES_CLEAN_CSV,
    HEROES_RAW_JSON,
    PATCH_REFERENCE_CSV,
    PROJECT_ROOT,
    SCHEMA_SQL_PATH,
    VISUALIZATIONS_DIR,
)
from src.load import load_warehouse
from src.transform import _classify_meta_quadrant, _normalize_hero_name, _safe_win_rate
from src.validate import DataValidationError, validate_datasets


def test_safe_win_rate_normal_and_zero_division() -> None:
    assert _safe_win_rate(50, 100) == 50.0
    assert _safe_win_rate(0, 0) == 0.0
    assert _safe_win_rate(0, 100) == 0.0
    assert _safe_win_rate(1, 3) == 33.3333


def test_normalize_hero_name() -> None:
    assert _normalize_hero_name("  Anti-Mage  ", "npc_dota_hero_antimage") == "Anti-Mage"
    assert _normalize_hero_name("", "npc_dota_hero_shadow_fiend") == "Shadow Fiend"
    assert _normalize_hero_name(None, None) == "Unknown Hero"


def test_classify_meta_quadrant() -> None:
    assert _classify_meta_quadrant(12.0, 52.5, 6.0) == "Meta Dominant"
    assert _classify_meta_quadrant(3.0, 53.0, 6.0) == "Hidden Gem / Specialist"
    assert _classify_meta_quadrant(14.0, 47.2, 6.0) == "Popular Underperformer"
    assert _classify_meta_quadrant(2.5, 46.0, 6.0) == "Niche / Out-of-Meta"


def test_raw_and_processed_files_exist() -> None:
    for path in (
        HEROES_RAW_JSON,
        HEROES_CLEAN_CSV,
        HERO_PERFORMANCE_CSV,
        HERO_SNAPSHOT_CSV,
        PATCH_REFERENCE_CSV,
        HERO_DAILY_TREND_CSV,
    ):
        assert path.exists(), f"File wajib tidak ditemukan: {path}"
        assert path.stat().st_size > 0, f"File kosong: {path}"


def test_validate_actual_datasets_passes() -> None:
    res = validate_datasets()
    assert res["all_passed"] is True
    assert res["failed_checks"] == 0


def test_validate_catches_invalid_win_gt_pick() -> None:
    heroes = pd.read_csv(HEROES_CLEAN_CSV)
    perf = pd.read_csv(HERO_PERFORMANCE_CSV).copy()
    snap = pd.read_csv(HERO_SNAPSHOT_CSV)
    patches = pd.read_csv(PATCH_REFERENCE_CSV)
    trend = pd.read_csv(HERO_DAILY_TREND_CSV)

    # Suntikkan anomali buatan hanya pada salinan memori untuk uji validasi
    perf.loc[0, "win_count"] = int(perf.loc[0, "pick_count"]) + 10
    with pytest.raises(DataValidationError):
        validate_datasets(heroes, perf, snap, patches, trend)


def test_warehouse_schema_and_foreign_keys() -> None:
    assert DATABASE_PATH.exists(), "warehouse.db tidak ditemukan"
    with sqlite3.connect(DATABASE_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        tables = {
            row[0]
            for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table';"
            ).fetchall()
        }
        expected = {
            "DIM_HERO",
            "DIM_TIME",
            "DIM_PATCH",
            "FACT_HERO_PERFORMANCE",
            "FACT_HERO_DAILY_TREND",
            "ETL_EXECUTION_LOG",
        }
        assert expected.issubset(tables)

        fk_errors = conn.execute("PRAGMA foreign_key_check;").fetchall()
        assert fk_errors == []

        hero_cnt = conn.execute("SELECT COUNT(*) FROM DIM_HERO").fetchone()[0]
        fact_cnt = conn.execute("SELECT COUNT(*) FROM FACT_HERO_PERFORMANCE").fetchone()[0]
        assert hero_cnt > 100
        assert fact_cnt >= hero_cnt

        view_cnt = conn.execute("SELECT COUNT(*) FROM VW_HERO_PERFORMANCE_LATEST").fetchone()[0]
        assert view_cnt == hero_cnt


def test_warehouse_idempotent_reload_no_duplicates(tmp_path: Path) -> None:
    temp_db = tmp_path / "test_warehouse.db"
    first = load_warehouse(db_path=temp_db, schema_path=SCHEMA_SQL_PATH)
    second = load_warehouse(db_path=temp_db, schema_path=SCHEMA_SQL_PATH)

    assert first["table_counts"]["DIM_HERO"] == second["table_counts"]["DIM_HERO"]
    assert first["table_counts"]["DIM_TIME"] == second["table_counts"]["DIM_TIME"]
    assert first["table_counts"]["DIM_PATCH"] == second["table_counts"]["DIM_PATCH"]
    assert (
        first["table_counts"]["FACT_HERO_PERFORMANCE"]
        == second["table_counts"]["FACT_HERO_PERFORMANCE"]
    )
    assert (
        first["table_counts"]["FACT_HERO_DAILY_TREND"]
        == second["table_counts"]["FACT_HERO_DAILY_TREND"]
    )
    # Audit log bertambah 1 setiap kali run
    assert second["table_counts"]["ETL_EXECUTION_LOG"] == first["table_counts"]["ETL_EXECUTION_LOG"] + 1


def test_visualizations_exist() -> None:
    expected_charts = [
        "01_top10_pick_count.png",
        "02_top10_win_rate.png",
        "03_pick_rate_vs_win_rate_comparison.png",
        "04_scatter_popularity_vs_effectiveness.png",
        "05_snapshot_trend_meta_dynamics.png",
        "06_performance_by_attribute_and_role.png",
    ]
    for fname in expected_charts:
        p = VISUALIZATIONS_DIR / fname
        assert p.exists(), f"Visualisasi tidak ditemukan: {p}"
        assert p.stat().st_size > 10_000, f"Ukuran visualisasi terlalu kecil: {p}"


def test_github_actions_workflow_yaml_valid() -> None:
    wf_path = PROJECT_ROOT / ".github" / "workflows" / "etl.yml"
    assert wf_path.exists(), "Workflow .github/workflows/etl.yml tidak ditemukan"
    parsed = yaml.safe_load(wf_path.read_text(encoding="utf-8"))
    assert isinstance(parsed, dict)
    assert "jobs" in parsed and "etl-pipeline" in parsed["jobs"]
    # PyYAML mem-parse kunci 'on' sebagai boolean True pada YAML 1.1
    triggers = parsed.get("on") or parsed.get(True)
    assert triggers is not None
    assert "schedule" in triggers
    assert "workflow_dispatch" in triggers
