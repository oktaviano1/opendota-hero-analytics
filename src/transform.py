"""Modul Data Cleaning, Transformasi, dan Pembuatan Dataset Analitik.

Mengubah raw JSON OpenDota API menjadi 5 dataset CSV yang bersih, tervalidasi,
serta terdokumentasi dengan laporan kualitas data sebelum dan sesudah cleaning:
1. heroes_clean.csv
2. hero_performance.csv
3. hero_snapshot.csv (akumulasi snapshot berkala anti-duplikasi)
4. patch_reference.csv
5. hero_daily_trend.csv (tren harian 7-hari bawaan API, dipisahkan tegas dari snapshot)
"""

from __future__ import annotations

import json
import math
from datetime import date, datetime, timedelta
from typing import Any

import numpy as np
import pandas as pd

from src.config import (
    HERO_DAILY_TREND_CSV,
    HERO_PERFORMANCE_CSV,
    HERO_SNAPSHOT_CSV,
    HEROES_CLEAN_CSV,
    HEROES_RAW_JSON,
    PATCH_REFERENCE_CSV,
    PATCHES_RAW_JSON,
    PRIMARY_ATTR_MAP,
    REPORTS_DIR,
    WIN_RATE_BASELINE_PCT,
    ensure_directories,
    setup_logging,
)


def _normalize_hero_name(localized_name: Any, internal_name: Any) -> str:
    """Menormalisasi nama hero agar bersih dari spasi berlebih dan tidak kosong."""
    if isinstance(localized_name, str) and localized_name.strip():
        return " ".join(localized_name.strip().split())
    if isinstance(internal_name, str) and internal_name.strip():
        cleaned = internal_name.replace("npc_dota_hero_", "").replace("_", " ").strip()
        return cleaned.title()
    return "Unknown Hero"


def _safe_win_rate(win_count: int, pick_count: int) -> float:
    """Menghitung Win Rate (%) secara aman terhadap pembagian dengan nol."""
    if pick_count <= 0:
        return 0.0
    return round((win_count / pick_count) * 100.0, 4)


def _classify_meta_quadrant(pick_rate: float, win_rate: float, median_pick_rate: float) -> str:
    """Mengklasifikasikan hero ke dalam 4 kuadran Popularitas vs Efektivitas."""
    high_pop = pick_rate >= median_pick_rate
    high_eff = win_rate >= WIN_RATE_BASELINE_PCT
    if high_pop and high_eff:
        return "Meta Dominant"
    if (not high_pop) and high_eff:
        return "Hidden Gem / Specialist"
    if high_pop and (not high_eff):
        return "Popular Underperformer"
    return "Niche / Out-of-Meta"


def _transform_patches(patches_raw: list[dict[str, Any]]) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Membersihkan daftar patch resmi Dota 2 dan mengidentifikasi patch terbaru."""
    rows: list[dict[str, Any]] = []
    for item in patches_raw:
        patch_id = int(item["id"])
        patch_version = str(item["name"]).strip()
        raw_date = str(item.get("date", "")).strip()
        parsed_date = raw_date[:10] if len(raw_date) >= 10 else "1970-01-01"
        rows.append(
            {
                "patch_id": patch_id,
                "patch_version": patch_version,
                "patch_date": parsed_date,
                "patch_timestamp_utc": raw_date,
            }
        )

    patch_df = (
        pd.DataFrame(rows)
        .drop_duplicates(subset=["patch_id"])
        .sort_values(by=["patch_date", "patch_id"], ascending=[True, True])
        .reset_index(drop=True)
    )
    active_patch = patch_df.iloc[-1].to_dict()
    return patch_df, active_patch


def _generate_data_quality_markdown(report: dict[str, Any]) -> str:
    """Menyusun laporan kualitas data sebelum dan sesudah cleaning dalam format Markdown."""
    before = report["before_cleaning"]
    after = report["after_cleaning"]
    actions = report["cleaning_actions"]

    missing_before_lines = [
        f"| `{col}` | {cnt} |"
        for col, cnt in sorted(before["missing_values_by_column"].items())
        if cnt > 0
    ]
    missing_before_table = (
        "\n".join(missing_before_lines)
        if missing_before_lines
        else "| *(tidak ada)* | 0 |"
    )

    action_lines = "\n".join(f"- {act}" for act in actions)

    return f"""# Laporan Kualitas Data (Sebelum dan Sesudah Cleaning)

**Waktu Ekstraksi (UTC):** `{report['extracted_at_utc']}`  
**Tanggal Snapshot:** `{report['snapshot_date']}`  
**Patch Aktif Terdeteksi:** `{report['active_patch_version']}` (rilis `{report['active_patch_date']}`)

## 1. Ringkasan Perbandingan Kualitas Data

| Metrik Kualitas Data | Sebelum Cleaning (Raw API) | Sesudah Cleaning (Processed) |
|---|---:|---:|
| Jumlah Baris Hero | {before['total_rows']} | {after['total_rows']} |
| Jumlah Hero ID Unik | {before['unique_hero_ids']} | {after['unique_hero_ids']} |
| Jumlah Duplikasi Hero ID | {before['duplicate_hero_ids']} | {after['duplicate_hero_ids']} |
| Jumlah Kolom dengan Missing Values | {before['columns_with_missing']} | {after['columns_with_missing']} |
| Total Sel Missing (pada kolom terpilih) | {before['total_missing_cells_selected']} | {after['total_missing_cells_selected']} |
| Baris dengan `win_count > pick_count` | {before['invalid_win_gt_pick']} | {after['invalid_win_gt_pick']} |
| Baris dengan `pick_count < 0` atau `win_count < 0` | {before['negative_counts']} | {after['negative_counts']} |
| Baris dengan `pick_count == 0` (risiko bagi nol) | {before['zero_pick_heroes']} | {after['zero_pick_heroes']} |
| Jumlah Hero `8_pick == 0` (Immortal API limit) | {before['rank8_zero_count']} | *(didokumentasikan)* |

## 2. Rincian Missing Values pada Data Mentah API

| Nama Kolom (Raw JSON) | Jumlah Nilai Kosong (`null`) |
|---|---:|
{missing_before_table}

## 3. Tindakan Data Cleaning dan Transformasi yang Diterapkan

{action_lines}
"""


def transform_all(extraction_result: dict[str, Any] | None = None) -> dict[str, Any]:
    """Menjalankan cleaning, transformasi, dan penyimpanan seluruh dataset CSV."""
    ensure_directories()
    logger = setup_logging()

    if extraction_result is None:
        heroes_doc = json.loads(HEROES_RAW_JSON.read_text(encoding="utf-8"))
        patches_doc = json.loads(PATCHES_RAW_JSON.read_text(encoding="utf-8"))
        heroes_raw = heroes_doc["data"]
        patches_raw = patches_doc["data"]
        extracted_at_utc = heroes_doc["extraction_metadata"]["extracted_at_utc"]
        snapshot_date = heroes_doc["extraction_metadata"]["snapshot_date"]
    else:
        heroes_raw = extraction_result["heroes_data"]
        patches_raw = extraction_result["patches_data"]
        extracted_at_utc = extraction_result["extracted_at_utc"]
        snapshot_date = extraction_result["snapshot_date"]

    logger.info("=== MULAI DATA CLEANING & TRANSFORMASI (%d hero) ===", len(heroes_raw))

    # 1. Transformasi referensi patch
    patch_df, active_patch = _transform_patches(patches_raw)
    active_patch_version = str(active_patch["patch_version"])
    active_patch_date = str(active_patch["patch_date"])
    active_patch_id = int(active_patch["patch_id"])

    # 2. Audit kualitas data SEBELUM cleaning
    raw_df = pd.DataFrame(heroes_raw)
    missing_raw_all = {
        col: int(raw_df[col].isna().sum()) for col in raw_df.columns
    }
    selected_audit_cols = [
        "id",
        "name",
        "localized_name",
        "primary_attr",
        "attack_type",
        "roles",
        "pub_pick",
        "pub_win",
        "pro_pick",
        "pro_win",
        "pro_ban",
        "turbo_picks",
        "turbo_wins",
        "base_health",
        "base_mana",
        "base_armor",
        "move_speed",
        "turn_rate",
    ]
    existing_audit_cols = [c for c in selected_audit_cols if c in raw_df.columns]
    raw_pick = pd.to_numeric(raw_df.get("pub_pick", 0), errors="coerce").fillna(0)
    raw_win = pd.to_numeric(raw_df.get("pub_win", 0), errors="coerce").fillna(0)
    rank8_zero_count = (
        int((pd.to_numeric(raw_df["8_pick"], errors="coerce").fillna(0) == 0).sum())
        if "8_pick" in raw_df.columns
        else 0
    )

    before_metrics = {
        "total_rows": int(len(raw_df)),
        "unique_hero_ids": int(raw_df["id"].nunique(dropna=True)),
        "duplicate_hero_ids": int(raw_df["id"].duplicated().sum()),
        "columns_with_missing": int(sum(1 for v in missing_raw_all.values() if v > 0)),
        "total_missing_cells_selected": int(raw_df[existing_audit_cols].isna().sum().sum()),
        "missing_values_by_column": missing_raw_all,
        "invalid_win_gt_pick": int((raw_win > raw_pick).sum()),
        "negative_counts": int(((raw_pick < 0) | (raw_win < 0)).sum()),
        "zero_pick_heroes": int((raw_pick == 0).sum()),
        "rank8_zero_count": rank8_zero_count,
    }

    cleaning_actions: list[str] = []

    # 3. Proses cleaning tiap record hero tanpa menghapus data secara sembarangan
    seen_ids: set[int] = set()
    heroes_clean_rows: list[dict[str, Any]] = []
    perf_rows: list[dict[str, Any]] = []
    trend_rows: list[dict[str, Any]] = []

    null_turn_rate_filled = 0
    clamped_win_count = 0
    duplicate_dropped = 0

    # Hitung median turn_rate dari data non-null untuk imputasi terkontrol bila diperlukan
    turn_rate_series = pd.to_numeric(raw_df.get("turn_rate"), errors="coerce")
    median_turn_rate = (
        round(float(turn_rate_series.median()), 4)
        if turn_rate_series.notna().any()
        else 0.6
    )

    snap_date_obj = date.fromisoformat(snapshot_date)

    for item in heroes_raw:
        hero_id = int(item["id"])
        if hero_id in seen_ids:
            duplicate_dropped += 1
            continue
        seen_ids.add(hero_id)

        internal_name = str(item.get("name", "")).strip()
        hero_name = _normalize_hero_name(item.get("localized_name"), internal_name)

        attr_code = str(item.get("primary_attr", "all")).strip().lower()
        if attr_code not in PRIMARY_ATTR_MAP:
            attr_code = "all"
        primary_attribute = PRIMARY_ATTR_MAP[attr_code]

        attack_type = str(item.get("attack_type", "Melee")).strip().title()
        if attack_type not in ("Melee", "Ranged"):
            attack_type = "Melee"

        raw_roles = item.get("roles") or []
        if not isinstance(raw_roles, list) or len(raw_roles) == 0:
            clean_roles = ["Unclassified"]
        else:
            clean_roles = [str(r).strip() for r in raw_roles if str(r).strip()]
            if not clean_roles:
                clean_roles = ["Unclassified"]
        primary_role = clean_roles[0]
        roles_joined = " | ".join(clean_roles)

        turn_rate_val = item.get("turn_rate")
        if turn_rate_val is None or (isinstance(turn_rate_val, float) and math.isnan(turn_rate_val)):
            turn_rate_clean = median_turn_rate
            null_turn_rate_filled += 1
        else:
            turn_rate_clean = round(float(turn_rate_val), 4)

        base_health = float(item.get("base_health") or 0.0)
        base_mana = float(item.get("base_mana") or 0.0)
        base_armor = float(item.get("base_armor") if item.get("base_armor") is not None else 0.0)
        move_speed = int(item.get("move_speed") or 0)
        cm_enabled = 1 if bool(item.get("cm_enabled", True)) else 0

        # Validasi metrik numerik publik, pro, dan turbo
        pick_count = max(0, int(item.get("pub_pick") or 0))
        win_count = max(0, int(item.get("pub_win") or 0))
        if win_count > pick_count:
            win_count = pick_count
            clamped_win_count += 1
        loss_count = pick_count - win_count
        win_rate = _safe_win_rate(win_count, pick_count)

        pro_pick = max(0, int(item.get("pro_pick") or 0))
        pro_win = min(pro_pick, max(0, int(item.get("pro_win") or 0)))
        pro_ban = max(0, int(item.get("pro_ban") or 0))
        pro_win_rate = _safe_win_rate(pro_win, pro_pick) if pro_pick > 0 else np.nan

        turbo_pick = max(0, int(item.get("turbo_picks") or 0))
        turbo_win = min(turbo_pick, max(0, int(item.get("turbo_wins") or 0)))
        turbo_win_rate = _safe_win_rate(turbo_win, turbo_pick)

        heroes_clean_rows.append(
            {
                "hero_id": hero_id,
                "hero_internal_name": internal_name,
                "hero_name": hero_name,
                "primary_attr_code": attr_code,
                "primary_attribute": primary_attribute,
                "attack_type": attack_type,
                "primary_role": primary_role,
                "roles": roles_joined,
                "role_count": len(clean_roles),
                "base_health": base_health,
                "base_mana": base_mana,
                "base_armor": base_armor,
                "move_speed": move_speed,
                "turn_rate": turn_rate_clean,
                "cm_enabled": cm_enabled,
            }
        )

        perf_rows.append(
            {
                "snapshot_date": snapshot_date,
                "patch_id": active_patch_id,
                "patch_version": active_patch_version,
                "hero_id": hero_id,
                "hero_name": hero_name,
                "primary_attribute": primary_attribute,
                "attack_type": attack_type,
                "primary_role": primary_role,
                "pick_count": pick_count,
                "win_count": win_count,
                "loss_count": loss_count,
                "win_rate": win_rate,
                "pro_pick_count": pro_pick,
                "pro_win_count": pro_win,
                "pro_ban_count": pro_ban,
                "pro_win_rate": pro_win_rate,
                "turbo_pick_count": turbo_pick,
                "turbo_win_count": turbo_win,
                "turbo_win_rate": turbo_win_rate,
                "extracted_at_utc": extracted_at_utc,
            }
        )

        # Ekstraksi tren harian 7-hari bawaan API (pub_pick_trend & pub_win_trend)
        pick_trend = item.get("pub_pick_trend") or []
        win_trend = item.get("pub_win_trend") or []
        trend_len = min(len(pick_trend), len(win_trend))
        for idx in range(trend_len):
            day_offset = idx - (trend_len - 1)  # -6, -5, -4, -3, -2, -1, 0
            trend_dt = (snap_date_obj + timedelta(days=day_offset)).isoformat()
            d_pick = max(0, int(pick_trend[idx] or 0))
            d_win = min(d_pick, max(0, int(win_trend[idx] or 0)))
            d_wr = _safe_win_rate(d_win, d_pick)
            trend_rows.append(
                {
                    "snapshot_date": snapshot_date,
                    "patch_version": active_patch_version,
                    "hero_id": hero_id,
                    "hero_name": hero_name,
                    "day_offset": day_offset,
                    "trend_date": trend_dt,
                    "daily_pick_count": d_pick,
                    "daily_win_count": d_win,
                    "daily_win_rate": d_wr,
                    "is_partial_day": 1 if day_offset == 0 else 0,
                }
            )

    heroes_clean_df = (
        pd.DataFrame(heroes_clean_rows)
        .sort_values("hero_id")
        .reset_index(drop=True)
    )
    perf_df = (
        pd.DataFrame(perf_rows)
        .sort_values("hero_id")
        .reset_index(drop=True)
    )
    trend_df = (
        pd.DataFrame(trend_rows)
        .sort_values(["hero_id", "day_offset"])
        .reset_index(drop=True)
    )

    # 4. Hitung Pick Rate (%), Effectiveness Score, dan Meta Quadrant
    # Dalam Dota 2 (5v5), setiap pertandingan memilih tepat 10 hero -> total_matches = sum(pick_count) / 10
    total_picks = float(perf_df["pick_count"].sum())
    estimated_total_matches = total_picks / 10.0 if total_picks > 0 else 0.0

    if estimated_total_matches > 0:
        perf_df["pick_rate"] = (
            (perf_df["pick_count"] / estimated_total_matches) * 100.0
        ).round(4)
    else:
        perf_df["pick_rate"] = 0.0

    perf_df["effectiveness_score"] = (
        (perf_df["win_rate"] - WIN_RATE_BASELINE_PCT)
        * np.log10(perf_df["pick_count"] + 1.0)
    ).round(4)

    median_pick_rate = float(perf_df["pick_rate"].median())
    perf_df["meta_quadrant"] = perf_df.apply(
        lambda row: _classify_meta_quadrant(
            float(row["pick_rate"]), float(row["win_rate"]), median_pick_rate
        ),
        axis=1,
    )

    # Susun urutan kolom hero_performance.csv
    perf_cols = [
        "snapshot_date",
        "patch_id",
        "patch_version",
        "hero_id",
        "hero_name",
        "primary_attribute",
        "attack_type",
        "primary_role",
        "pick_count",
        "win_count",
        "loss_count",
        "win_rate",
        "pick_rate",
        "pro_pick_count",
        "pro_win_count",
        "pro_ban_count",
        "pro_win_rate",
        "turbo_pick_count",
        "turbo_win_count",
        "turbo_win_rate",
        "effectiveness_score",
        "meta_quadrant",
        "extracted_at_utc",
    ]
    perf_df = perf_df[perf_cols]

    # 5. Bangun hero_snapshot.csv secara inkremental & idempoten (anti-duplikasi)
    snapshot_cols = [
        "snapshot_date",
        "extracted_at_utc",
        "patch_version",
        "hero_id",
        "hero_name",
        "pick_count",
        "win_count",
        "loss_count",
        "win_rate",
        "pick_rate",
        "effectiveness_score",
        "meta_quadrant",
    ]
    current_snapshot_df = perf_df[snapshot_cols].copy()

    if HERO_SNAPSHOT_CSV.exists():
        existing_snap_df = pd.read_csv(HERO_SNAPSHOT_CSV)
        combined_snap_df = pd.concat(
            [existing_snap_df, current_snapshot_df], ignore_index=True
        )
        # Pertahankan versi terbaru jika dijalankan ulang pada tanggal snapshot yang sama
        snapshot_df = (
            combined_snap_df.drop_duplicates(
                subset=["snapshot_date", "hero_id"], keep="last"
            )
            .sort_values(["snapshot_date", "hero_id"])
            .reset_index(drop=True)
        )
    else:
        snapshot_df = current_snapshot_df.sort_values(
            ["snapshot_date", "hero_id"]
        ).reset_index(drop=True)

    # 6. Simpan seluruh dataset hasil cleaning & transformasi
    heroes_clean_df.to_csv(HEROES_CLEAN_CSV, index=False, encoding="utf-8")
    perf_df.to_csv(HERO_PERFORMANCE_CSV, index=False, encoding="utf-8")
    snapshot_df.to_csv(HERO_SNAPSHOT_CSV, index=False, encoding="utf-8")
    patch_df.to_csv(PATCH_REFERENCE_CSV, index=False, encoding="utf-8")
    trend_df.to_csv(HERO_DAILY_TREND_CSV, index=False, encoding="utf-8")

    # 7. Dokumentasikan seluruh tindakan cleaning & hitung metrik SESUDAH cleaning
    cleaning_actions.extend(
        [
            f"Menormalisasi nama hero (`localized_name`), pemetaan kode `primary_attr` (`str`/`agi`/`int`/`all`) ke label lengkap, serta penyeragaman format `roles` dipisahkan tanda `|`.",
            f"Menangani nilai kosong (`null`) pada kolom `turn_rate` sebanyak {null_turn_rate_filled} hero menggunakan imputasi median nilai non-null (`{median_turn_rate}`) tanpa menghapus baris hero.",
            f"Memeriksa dan menghapus duplikasi `hero_id`: ditemukan {duplicate_dropped} duplikat.",
            f"Memvalidasi konsistensi numerik `win_count <= pick_count` (koreksi clamp: {clamped_win_count} baris) dan menghitung `loss_count = pick_count - win_count`.",
            "Menghitung `win_rate = (win_count / pick_count) * 100%` dengan proteksi pembagian nol (`pick_count == 0 -> 0.0`).",
            f"Menghitung `pick_rate` berbasis estimasi total pertandingan 5v5 (`SUM(pub_pick) / 10 = {estimated_total_matches:,.1f}` pertandingan), `effectiveness_score`, dan klasifikasi 4 kuadran `meta_quadrant` (median pick rate = `{median_pick_rate:.4f}%`).",
            f"Mencatat temuan keterbatasan sumber API: {rank8_zero_count} dari {len(raw_df)} hero memiliki `8_pick = 0` pada bracket Immortal (dampak kebijakan privasi data pertandingan rank tinggi Valve), sehingga agregasi utama menggunakan `pub_pick` dan `pub_win`.",
            "Memisahkan tren harian 7-hari bawaan API (`hero_daily_trend.csv`) dari akumulasi snapshot historis koleksi sendiri (`hero_snapshot.csv`) dengan mekanisme deduplikasi `(snapshot_date, hero_id)`.",
        ]
    )

    after_metrics = {
        "total_rows": int(len(heroes_clean_df)),
        "unique_hero_ids": int(heroes_clean_df["hero_id"].nunique()),
        "duplicate_hero_ids": int(heroes_clean_df["hero_id"].duplicated().sum()),
        "columns_with_missing": int(
            (heroes_clean_df.isna().sum() > 0).sum()
        ),
        "total_missing_cells_selected": int(heroes_clean_df.isna().sum().sum()),
        "invalid_win_gt_pick": int((perf_df["win_count"] > perf_df["pick_count"]).sum()),
        "negative_counts": int(
            ((perf_df["pick_count"] < 0) | (perf_df["win_count"] < 0)).sum()
        ),
        "zero_pick_heroes": int((perf_df["pick_count"] == 0).sum()),
        "estimated_total_matches": round(estimated_total_matches, 2),
        "median_pick_rate_pct": round(median_pick_rate, 4),
    }

    dq_report = {
        "extracted_at_utc": extracted_at_utc,
        "snapshot_date": snapshot_date,
        "active_patch_id": active_patch_id,
        "active_patch_version": active_patch_version,
        "active_patch_date": active_patch_date,
        "before_cleaning": before_metrics,
        "after_cleaning": after_metrics,
        "cleaning_actions": cleaning_actions,
        "dataset_row_counts": {
            "heroes_clean.csv": int(len(heroes_clean_df)),
            "hero_performance.csv": int(len(perf_df)),
            "hero_snapshot.csv": int(len(snapshot_df)),
            "patch_reference.csv": int(len(patch_df)),
            "hero_daily_trend.csv": int(len(trend_df)),
        },
    }

    (REPORTS_DIR / "data_quality_report.json").write_text(
        json.dumps(dq_report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (REPORTS_DIR / "data_quality_report.md").write_text(
        _generate_data_quality_markdown(dq_report), encoding="utf-8"
    )

    logger.info(
        "Transformasi selesai | heroes=%d, snapshots=%d, patches=%d, daily_trend=%d",
        len(heroes_clean_df),
        len(snapshot_df),
        len(patch_df),
        len(trend_df),
    )

    return {
        "heroes_clean": heroes_clean_df,
        "hero_performance": perf_df,
        "hero_snapshot": snapshot_df,
        "patch_reference": patch_df,
        "hero_daily_trend": trend_df,
        "active_patch": active_patch,
        "snapshot_date": snapshot_date,
        "extracted_at_utc": extracted_at_utc,
        "data_quality_report": dq_report,
    }


if __name__ == "__main__":
    out = transform_all()
    print("Transformation complete:", out["data_quality_report"]["dataset_row_counts"])
