"""Modul Validasi Data sebelum Loading ke Data Warehouse.

Memeriksa kelengkapan kolom, ketiadaan duplikasi kunci, konsistensi relasional
antar-dataset, validitas rentang numerik, serta integritas rumus win rate.
"""

from __future__ import annotations

from typing import Any

import pandas as pd

from src.config import (
    HERO_DAILY_TREND_CSV,
    HERO_PERFORMANCE_CSV,
    HERO_SNAPSHOT_CSV,
    HEROES_CLEAN_CSV,
    PATCH_REFERENCE_CSV,
    setup_logging,
)


class DataValidationError(ValueError):
    """Exception ketika satu atau lebih aturan validasi data gagal."""


def validate_datasets(
    heroes_clean: pd.DataFrame | None = None,
    hero_performance: pd.DataFrame | None = None,
    hero_snapshot: pd.DataFrame | None = None,
    patch_reference: pd.DataFrame | None = None,
    hero_daily_trend: pd.DataFrame | None = None,
) -> dict[str, Any]:
    """Menjalankan serangkaian pemeriksaan kualitas dan integritas data."""
    logger = setup_logging()
    logger.info("=== MULAI VALIDASI DATASET ===")

    if heroes_clean is None:
        heroes_clean = pd.read_csv(HEROES_CLEAN_CSV)
    if hero_performance is None:
        hero_performance = pd.read_csv(HERO_PERFORMANCE_CSV)
    if hero_snapshot is None:
        hero_snapshot = pd.read_csv(HERO_SNAPSHOT_CSV)
    if patch_reference is None:
        patch_reference = pd.read_csv(PATCH_REFERENCE_CSV)
    if hero_daily_trend is None:
        hero_daily_trend = pd.read_csv(HERO_DAILY_TREND_CSV)

    checks: list[dict[str, Any]] = []
    failures: list[str] = []

    def record(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "passed": bool(passed), "detail": detail})
        if not passed:
            failures.append(f"{name}: {detail}")

    # 1. Dataset tidak kosong
    record("heroes_clean_non_empty", len(heroes_clean) > 0, f"rows={len(heroes_clean)}")
    record("hero_performance_non_empty", len(hero_performance) > 0, f"rows={len(hero_performance)}")
    record("hero_snapshot_non_empty", len(hero_snapshot) > 0, f"rows={len(hero_snapshot)}")
    record("patch_reference_non_empty", len(patch_reference) > 0, f"rows={len(patch_reference)}")

    # 2. Ketiadaan duplikasi kunci utama
    dup_heroes = int(heroes_clean["hero_id"].duplicated().sum())
    record("no_duplicate_hero_id", dup_heroes == 0, f"duplicates={dup_heroes}")

    dup_perf = int(hero_performance.duplicated(subset=["snapshot_date", "hero_id"]).sum())
    record("no_duplicate_performance_grain", dup_perf == 0, f"duplicates={dup_perf}")

    dup_snap = int(hero_snapshot.duplicated(subset=["snapshot_date", "hero_id"]).sum())
    record("no_duplicate_snapshot_grain", dup_snap == 0, f"duplicates={dup_snap}")

    dup_patch = int(patch_reference["patch_version"].duplicated().sum())
    record("no_duplicate_patch_version", dup_patch == 0, f"duplicates={dup_patch}")

    # 3. Tidak ada nilai kosong pada kolom wajib
    req_hero_cols = ["hero_id", "hero_name", "primary_attribute", "attack_type", "roles"]
    null_hero = int(heroes_clean[req_hero_cols].isna().sum().sum())
    record("heroes_required_non_null", null_hero == 0, f"nulls={null_hero}")

    req_perf_cols = ["snapshot_date", "patch_version", "hero_id", "pick_count", "win_count", "loss_count", "win_rate"]
    null_perf = int(hero_performance[req_perf_cols].isna().sum().sum())
    record("performance_required_non_null", null_perf == 0, f"nulls={null_perf}")

    # 4. Validasi domain nilai numerik & aritmetika
    neg_counts = int(
        (
            (hero_performance["pick_count"] < 0)
            | (hero_performance["win_count"] < 0)
            | (hero_performance["loss_count"] < 0)
        ).sum()
    )
    record("non_negative_counts", neg_counts == 0, f"invalid_rows={neg_counts}")

    win_gt_pick = int((hero_performance["win_count"] > hero_performance["pick_count"]).sum())
    record("win_le_pick", win_gt_pick == 0, f"invalid_rows={win_gt_pick}")

    loss_mismatch = int(
        (
            hero_performance["loss_count"]
            != (hero_performance["pick_count"] - hero_performance["win_count"])
        ).sum()
    )
    record("loss_equals_pick_minus_win", loss_mismatch == 0, f"mismatches={loss_mismatch}")

    wr_range = int(
        ((hero_performance["win_rate"] < 0.0) | (hero_performance["win_rate"] > 100.0)).sum()
    )
    record("win_rate_in_0_100", wr_range == 0, f"out_of_range={wr_range}")

    # Verifikasi ulang rumus Win Rate terhadap toleransi pembulatan 0.01%
    recalc_wr = hero_performance.apply(
        lambda r: 0.0 if r["pick_count"] == 0 else (r["win_count"] / r["pick_count"]) * 100.0,
        axis=1,
    )
    max_wr_diff = float((hero_performance["win_rate"] - recalc_wr).abs().max())
    record("win_rate_formula_accuracy", max_wr_diff <= 0.01, f"max_abs_diff={max_wr_diff:.6f}")

    # 5. Konsistensi referensial antar tabel (Hero ID & Patch Version)
    hero_ids_clean = set(heroes_clean["hero_id"].tolist())
    hero_ids_perf = set(hero_performance["hero_id"].tolist())
    orphan_perf_heroes = len(hero_ids_perf - hero_ids_clean)
    record("referential_hero_id_match", orphan_perf_heroes == 0, f"orphans={orphan_perf_heroes}")

    patch_versions_ref = set(patch_reference["patch_version"].astype(str).tolist())
    patch_versions_perf = set(hero_performance["patch_version"].astype(str).tolist())
    orphan_patches = len(patch_versions_perf - patch_versions_ref)
    record("referential_patch_match", orphan_patches == 0, f"orphans={orphan_patches}")

    # 6. Validasi tren harian bawaan API
    if len(hero_daily_trend) > 0:
        dup_trend = int(
            hero_daily_trend.duplicated(subset=["snapshot_date", "hero_id", "day_offset"]).sum()
        )
        record("no_duplicate_daily_trend", dup_trend == 0, f"duplicates={dup_trend}")

    summary = {
        "total_checks": len(checks),
        "passed_checks": sum(1 for c in checks if c["passed"]),
        "failed_checks": len(failures),
        "all_passed": len(failures) == 0,
        "checks": checks,
    }

    if failures:
        logger.error("Validasi GAGAL (%d kegagalan): %s", len(failures), failures)
        raise DataValidationError("; ".join(failures))

    logger.info(
        "Validasi BERHASIL: %d/%d pemeriksaan lulus tanpa error.",
        summary["passed_checks"],
        summary["total_checks"],
    )
    return summary


if __name__ == "__main__":
    res = validate_datasets()
    print(f"Validation passed: {res['passed_checks']}/{res['total_checks']}")
