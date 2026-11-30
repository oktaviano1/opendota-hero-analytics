"""Modul Analisis Data Berbasis SQLite Data Warehouse.

Menjalankan query OLAP pada Star Schema (DIM_HERO, DIM_TIME, DIM_PATCH,
FACT_HERO_PERFORMANCE, FACT_HERO_DAILY_TREND) untuk menghasilkan statistik
deskriptif, korelasi popularitas vs efektivitas, analisis 4 kuadran meta,
stabilitas harian, dan perbandingan berdasarkan atribut serta peran hero.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from src.config import DATABASE_PATH, REPORTS_DIR, ensure_directories, setup_logging


def _load_warehouse_frames(db_path: Path) -> dict[str, pd.DataFrame]:
    """Membaca tabel analitik utama dari SQLite Data Warehouse."""
    with sqlite3.connect(db_path) as conn:
        latest_df = pd.read_sql_query("SELECT * FROM VW_HERO_PERFORMANCE_LATEST;", conn)
        trend_df = pd.read_sql_query(
            """
            SELECT
                h.hero_id,
                h.hero_name,
                h.primary_attribute,
                p.patch_version,
                t.snapshot_date,
                d.day_offset,
                d.trend_date,
                d.daily_pick_count,
                d.daily_win_count,
                d.daily_win_rate,
                d.is_partial_day
            FROM FACT_HERO_DAILY_TREND d
            JOIN DIM_HERO  h ON d.hero_key          = h.hero_key
            JOIN DIM_TIME  t ON d.snapshot_time_key = t.time_key
            JOIN DIM_PATCH p ON d.patch_key         = p.patch_key
            WHERE d.snapshot_time_key = (SELECT MAX(time_key) FROM DIM_TIME)
            ORDER BY h.hero_id, d.day_offset;
            """,
            conn,
        )
        snapshots_df = pd.read_sql_query(
            """
            SELECT
                t.snapshot_date,
                p.patch_version,
                COUNT(f.hero_key) AS hero_count,
                SUM(f.pick_count) AS total_picks,
                ROUND(AVG(f.win_rate), 4) AS avg_win_rate
            FROM FACT_HERO_PERFORMANCE f
            JOIN DIM_TIME  t ON f.time_key  = t.time_key
            JOIN DIM_PATCH p ON f.patch_key = p.patch_key
            GROUP BY t.snapshot_date, p.patch_version
            ORDER BY t.snapshot_date;
            """,
            conn,
        )
        patches_df = pd.read_sql_query(
            "SELECT patch_id, patch_version, patch_date FROM DIM_PATCH ORDER BY patch_date;",
            conn,
        )
    return {
        "latest": latest_df,
        "daily_trend": trend_df,
        "snapshots": snapshots_df,
        "patches": patches_df,
    }


def _build_analysis_markdown(summary: dict[str, Any]) -> str:
    """Menyusun ringkasan analisis dalam format Markdown akademis."""
    ov = summary["overview"]
    corr = summary["popularity_vs_effectiveness"]

    top_pick_rows = "\n".join(
        f"| {i} | {r['hero_name']} | {r['primary_attribute']} | {r['pick_count']:,} | {r['pick_rate']:.2f}% | {r['win_rate']:.2f}% | {r['meta_quadrant']} |"
        for i, r in enumerate(summary["top10_pick_count"], start=1)
    )
    top_wr_rows = "\n".join(
        f"| {i} | {r['hero_name']} | {r['primary_attribute']} | {r['win_rate']:.2f}% | {r['pick_count']:,} | {r['pick_rate']:.2f}% | {r['meta_quadrant']} |"
        for i, r in enumerate(summary["top10_win_rate"], start=1)
    )
    under_rows = "\n".join(
        f"| {i} | {r['hero_name']} | {r['pick_count']:,} | {r['pick_rate']:.2f}% | {r['win_rate']:.2f}% |"
        for i, r in enumerate(summary["popular_underperformers_top5"], start=1)
    )
    stable_rows = "\n".join(
        f"| {i} | {r['hero_name']} | {r['mean_daily_win_rate']:.2f}% | {r['std_daily_win_rate']:.4f}% | {r['total_6day_picks']:,} |"
        for i, r in enumerate(summary["most_stable_heroes_top5"], start=1)
    )
    attr_rows = "\n".join(
        f"| {r['primary_attribute']} | {r['hero_count']} | {r['avg_win_rate']:.2f}% | {r['avg_pick_rate']:.2f}% | {r['total_picks']:,} |"
        for r in summary["by_primary_attribute"]
    )
    role_rows = "\n".join(
        f"| {r['primary_role']} | {r['hero_count']} | {r['avg_win_rate']:.2f}% | {r['avg_pick_rate']:.2f}% | {r['total_picks']:,} |"
        for r in summary["by_primary_role"]
    )

    return f"""# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `{ov['latest_snapshot_date']}`  
**Patch Aktif:** `{ov['active_patch_version']}` (rilis `{ov['active_patch_date']}`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `{ov['snapshot_dates_collected']}` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** {ov['total_heroes']} hero
- **Total Pick Publik (Jendela 7-Hari API):** {ov['total_pub_picks']:,} pick
- **Estimasi Total Pertandingan Publik (5v5):** {ov['estimated_total_matches']:,.0f} pertandingan
- **Rata-rata Win Rate:** {ov['mean_win_rate']:.2f}% (Median: {ov['median_win_rate']:.2f}%, Std: {ov['std_win_rate']:.2f}%)
- **Rentang Win Rate:** {ov['min_win_rate']:.2f}% ({ov['lowest_win_rate_hero']}) s.d. {ov['max_win_rate']:.2f}% ({ov['highest_win_rate_hero']})
- **Median Pick Rate:** {ov['median_pick_rate']:.2f}% (Tertinggi: {ov['max_pick_rate']:.2f}% pada {ov['most_popular_hero']})
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = {corr['pearson_r']:.4f}`, Spearman `rho = {corr['spearman_rho']:.4f}` ({corr['interpretation']})

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): {corr['quadrant_counts'].get('Meta Dominant', 0)} hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): {corr['quadrant_counts'].get('Hidden Gem / Specialist', 0)} hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): {corr['quadrant_counts'].get('Popular Underperformer', 0)} hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): {corr['quadrant_counts'].get('Niche / Out-of-Meta', 0)} hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
{top_pick_rows}

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
{top_wr_rows}

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
{under_rows}

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
{stable_rows}

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
{attr_rows}

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
{role_rows}

## 9. Catatan Metodologis Dinamika Meta

{summary['meta_dynamics_limitation_note']}
"""


def run_analysis(db_path: Path = DATABASE_PATH) -> dict[str, Any]:
    """Menjalankan analisis lengkap dari SQLite Data Warehouse."""
    ensure_directories()
    logger = setup_logging()
    logger.info("=== MULAI ANALISIS DATA WAREHOUSE ===")

    frames = _load_warehouse_frames(db_path)
    df = frames["latest"]
    trend_df = frames["daily_trend"]
    snapshots_df = frames["snapshots"]

    total_picks = int(df["pick_count"].sum())
    estimated_matches = total_picks / 10.0

    # Korelasi Pick Rate vs Win Rate (Spearman dihitung via Pearson pada peringkat agar bebas dependensi scipy)
    pearson_r = float(df["pick_rate"].corr(df["win_rate"], method="pearson"))
    spearman_rho = float(df["pick_rate"].rank().corr(df["win_rate"].rank(), method="pearson"))

    abs_r = abs(pearson_r)
    if abs_r < 0.2:
        corr_strength = "sangat lemah"
    elif abs_r < 0.4:
        corr_strength = "lemah"
    elif abs_r < 0.6:
        corr_strength = "sedang"
    else:
        corr_strength = "kuat"
    corr_dir = "positif" if pearson_r >= 0 else "negatif"
    corr_interp = (
        f"Korelasi linear {corr_dir} {corr_strength} (r={pearson_r:.4f}); "
        "popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi."
    )

    most_pop_row = df.sort_values("pick_count", ascending=False).iloc[0]
    highest_wr_row = df.sort_values("win_rate", ascending=False).iloc[0]
    lowest_wr_row = df.sort_values("win_rate", ascending=True).iloc[0]

    top10_pick = (
        df.sort_values("pick_count", ascending=False)
        .head(10)[
            [
                "hero_id",
                "hero_name",
                "primary_attribute",
                "attack_type",
                "primary_role",
                "pick_count",
                "win_count",
                "loss_count",
                "pick_rate",
                "win_rate",
                "effectiveness_score",
                "meta_quadrant",
            ]
        ]
        .to_dict(orient="records")
    )

    top10_wr = (
        df.sort_values("win_rate", ascending=False)
        .head(10)[
            [
                "hero_id",
                "hero_name",
                "primary_attribute",
                "attack_type",
                "primary_role",
                "pick_count",
                "win_count",
                "loss_count",
                "pick_rate",
                "win_rate",
                "effectiveness_score",
                "meta_quadrant",
            ]
        ]
        .to_dict(orient="records")
    )

    bottom10_wr = (
        df.sort_values("win_rate", ascending=True)
        .head(10)[["hero_id", "hero_name", "primary_attribute", "pick_count", "pick_rate", "win_rate", "meta_quadrant"]]
        .to_dict(orient="records")
    )

    top10_eff = (
        df.sort_values("effectiveness_score", ascending=False)
        .head(10)[["hero_id", "hero_name", "primary_attribute", "pick_count", "pick_rate", "win_rate", "effectiveness_score", "meta_quadrant"]]
        .to_dict(orient="records")
    )

    pop_under = (
        df[df["meta_quadrant"] == "Popular Underperformer"]
        .sort_values("pick_count", ascending=False)
        .head(5)[["hero_id", "hero_name", "primary_attribute", "pick_count", "pick_rate", "win_rate"]]
        .to_dict(orient="records")
    )

    hidden_gems = (
        df[df["meta_quadrant"] == "Hidden Gem / Specialist"]
        .sort_values("win_rate", ascending=False)
        .head(5)[["hero_id", "hero_name", "primary_attribute", "pick_count", "pick_rate", "win_rate"]]
        .to_dict(orient="records")
    )

    meta_dominant = (
        df[df["meta_quadrant"] == "Meta Dominant"]
        .sort_values("effectiveness_score", ascending=False)
        .head(5)[["hero_id", "hero_name", "primary_attribute", "pick_count", "pick_rate", "win_rate", "effectiveness_score"]]
        .to_dict(orient="records")
    )

    # Stabilitas harian berbasis 6 hari penuh terakhir (is_partial_day == 0) dari tren asli API
    full_days = trend_df[trend_df["is_partial_day"] == 0].copy()
    stability_list: list[dict[str, Any]] = []
    biggest_movers_list: list[dict[str, Any]] = []

    if not full_days.empty:
        stab_agg = (
            full_days.groupby(["hero_id", "hero_name"], as_index=False)
            .agg(
                mean_daily_win_rate=("daily_win_rate", "mean"),
                std_daily_win_rate=("daily_win_rate", "std"),
                min_daily_win_rate=("daily_win_rate", "min"),
                max_daily_win_rate=("daily_win_rate", "max"),
                total_6day_picks=("daily_pick_count", "sum"),
            )
            .fillna(0.0)
        )
        # Filter hero dengan volume cukup (>= median 6-day picks) agar stabilitas tidak bias sampel kecil
        med_6d = float(stab_agg["total_6day_picks"].median())
        stable_candidates = stab_agg[stab_agg["total_6day_picks"] >= med_6d].sort_values(
            "std_daily_win_rate", ascending=True
        )
        stability_list = stable_candidates.head(5).round(4).to_dict(orient="records")

        # Hitung perubahan win rate dari hari ke-1 (-6) ke hari ke-6 (-1)
        first_day = full_days[full_days["day_offset"] == full_days["day_offset"].min()][
            ["hero_id", "hero_name", "daily_win_rate"]
        ].rename(columns={"daily_win_rate": "wr_start"})
        last_day = full_days[full_days["day_offset"] == full_days["day_offset"].max()][
            ["hero_id", "daily_win_rate"]
        ].rename(columns={"daily_win_rate": "wr_end"})
        delta_df = first_day.merge(last_day, on="hero_id")
        delta_df["wr_delta_6d"] = (delta_df["wr_end"] - delta_df["wr_start"]).round(4)
        delta_df["abs_delta"] = delta_df["wr_delta_6d"].abs()
        biggest_movers_list = (
            delta_df.sort_values("abs_delta", ascending=False)
            .head(5)[["hero_id", "hero_name", "wr_start", "wr_end", "wr_delta_6d"]]
            .to_dict(orient="records")
        )

    # Agregasi berdasarkan atribut primer, tipe serangan, dan peran utama
    by_attr = (
        df.groupby("primary_attribute", as_index=False)
        .agg(
            hero_count=("hero_id", "count"),
            avg_win_rate=("win_rate", "mean"),
            median_win_rate=("win_rate", "median"),
            avg_pick_rate=("pick_rate", "mean"),
            total_picks=("pick_count", "sum"),
        )
        .sort_values("avg_win_rate", ascending=False)
        .round(4)
        .to_dict(orient="records")
    )

    by_attack = (
        df.groupby("attack_type", as_index=False)
        .agg(
            hero_count=("hero_id", "count"),
            avg_win_rate=("win_rate", "mean"),
            avg_pick_rate=("pick_rate", "mean"),
            total_picks=("pick_count", "sum"),
        )
        .sort_values("avg_win_rate", ascending=False)
        .round(4)
        .to_dict(orient="records")
    )

    by_role = (
        df.groupby("primary_role", as_index=False)
        .agg(
            hero_count=("hero_id", "count"),
            avg_win_rate=("win_rate", "mean"),
            avg_pick_rate=("pick_rate", "mean"),
            total_picks=("pick_count", "sum"),
        )
        .sort_values("avg_win_rate", ascending=False)
        .round(4)
        .to_dict(orient="records")
    )

    quadrant_counts = {
        str(k): int(v) for k, v in df["meta_quadrant"].value_counts().items()
    }

    snapshot_count = int(len(snapshots_df))
    if snapshot_count <= 1:
        limitation_note = (
            f"Saat laporan disusun, Data Warehouse telah memuat {snapshot_count} titik tanggal snapshot "
            f"hasil koleksi sendiri ({df['snapshot_date'].iloc[0]} pada Patch {df['patch_version'].iloc[0]}). "
            "Oleh karena itu, perubahan meta lintas-patch jangka panjang BELUM dapat disimpulkan dari "
            "snapshot mandiri saja. Sebagai pelengkap yang sah secara metodologis, analisis dinamika "
            "jangka pendek memanfaatkan deret harian 6 hari penuh asli dari endpoint /heroStats "
            "(pub_pick_trend & pub_win_trend), sedangkan akumulasi snapshot lintas-hari dan lintas-patch "
            "dirancang terbentuk otomatis melalui jadwal harian GitHub Actions."
        )
    else:
        limitation_note = (
            f"Data Warehouse telah mengumpulkan {snapshot_count} titik tanggal snapshot mandiri "
            f"beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal."
        )

    summary: dict[str, Any] = {
        "overview": {
            "latest_snapshot_date": str(df["snapshot_date"].iloc[0]),
            "active_patch_version": str(df["patch_version"].iloc[0]),
            "active_patch_date": str(df["patch_date"].iloc[0]),
            "total_heroes": int(len(df)),
            "total_pub_picks": total_picks,
            "estimated_total_matches": round(estimated_matches, 1),
            "mean_win_rate": round(float(df["win_rate"].mean()), 4),
            "median_win_rate": round(float(df["win_rate"].median()), 4),
            "std_win_rate": round(float(df["win_rate"].std()), 4),
            "min_win_rate": round(float(lowest_wr_row["win_rate"]), 4),
            "lowest_win_rate_hero": str(lowest_wr_row["hero_name"]),
            "max_win_rate": round(float(highest_wr_row["win_rate"]), 4),
            "highest_win_rate_hero": str(highest_wr_row["hero_name"]),
            "median_pick_rate": round(float(df["pick_rate"].median()), 4),
            "max_pick_rate": round(float(most_pop_row["pick_rate"]), 4),
            "most_popular_hero": str(most_pop_row["hero_name"]),
            "most_popular_pick_count": int(most_pop_row["pick_count"]),
            "snapshot_dates_collected": snapshot_count,
            "total_patches_in_dim": int(len(frames["patches"])),
        },
        "popularity_vs_effectiveness": {
            "pearson_r": round(pearson_r, 4),
            "spearman_rho": round(spearman_rho, 4),
            "interpretation": corr_interp,
            "quadrant_counts": quadrant_counts,
        },
        "top10_pick_count": top10_pick,
        "top10_win_rate": top10_wr,
        "bottom10_win_rate": bottom10_wr,
        "top10_effectiveness": top10_eff,
        "meta_dominant_top5": meta_dominant,
        "hidden_gems_top5": hidden_gems,
        "popular_underperformers_top5": pop_under,
        "most_stable_heroes_top5": stability_list,
        "biggest_6day_movers_top5": biggest_movers_list,
        "by_primary_attribute": by_attr,
        "by_attack_type": by_attack,
        "by_primary_role": by_role,
        "snapshot_history": snapshots_df.to_dict(orient="records"),
        "meta_dynamics_limitation_note": limitation_note,
    }

    (REPORTS_DIR / "analysis_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (REPORTS_DIR / "analysis_summary.md").write_text(
        _build_analysis_markdown(summary), encoding="utf-8"
    )

    logger.info(
        "Analisis selesai | heroes=%d, pearson_r=%.4f, most_pop=%s, top_wr=%s",
        summary["overview"]["total_heroes"],
        pearson_r,
        summary["overview"]["most_popular_hero"],
        summary["overview"]["highest_win_rate_hero"],
    )
    return summary


if __name__ == "__main__":
    res = run_analysis()
    print("Analysis overview:", json.dumps(res["overview"], indent=2))
