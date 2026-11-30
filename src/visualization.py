"""Modul Visualisasi Data Analitik (PNG Resolusi Tinggi 300 DPI).

Menghasilkan 6 visualisasi utama ke outputs/visualizations/:
1. 01_top10_pick_count.png
2. 02_top10_win_rate.png
3. 03_pick_rate_vs_win_rate_comparison.png
4. 04_scatter_popularity_vs_effectiveness.png
5. 05_snapshot_trend_meta_dynamics.png
6. 06_performance_by_attribute_and_role.png
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from src.config import DATABASE_PATH, VISUALIZATIONS_DIR, ensure_directories, setup_logging

# Palet warna profesional yang ramah cetak dan konsisten secara akademis
QUADRANT_COLORS = {
    "Meta Dominant": "#1b7837",
    "Hidden Gem / Specialist": "#2166ac",
    "Popular Underperformer": "#d95f02",
    "Niche / Out-of-Meta": "#7570b3",
}

ATTR_COLORS = {
    "Strength": "#c0392b",
    "Agility": "#27ae60",
    "Intelligence": "#2980b9",
    "Universal": "#8e44ad",
}


def _configure_style() -> None:
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.5,
            "axes.labelweight": "bold",
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "legend.fontsize": 9,
            "figure.facecolor": "white",
            "axes.facecolor": "#fbfcfd",
            "savefig.dpi": 300,
        }
    )


def _add_source_footer(fig: plt.Figure, text: str) -> None:
    fig.text(
        0.01,
        0.008,
        text,
        fontsize=8,
        color="#555555",
        style="italic",
    )


def generate_visualizations(db_path: Path = DATABASE_PATH) -> list[str]:
    """Membuat seluruh grafik PNG dari SQLite Data Warehouse."""
    ensure_directories()
    logger = setup_logging()
    _configure_style()

    logger.info("=== MULAI PEMBUATAN VISUALISASI PNG ===")

    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query("SELECT * FROM VW_HERO_PERFORMANCE_LATEST;", conn)
        trend_df = pd.read_sql_query(
            """
            SELECT
                h.hero_id,
                h.hero_name,
                d.day_offset,
                d.trend_date,
                d.daily_pick_count,
                d.daily_win_count,
                d.daily_win_rate,
                d.is_partial_day
            FROM FACT_HERO_DAILY_TREND d
            JOIN DIM_HERO h ON d.hero_key = h.hero_key
            WHERE d.snapshot_time_key = (SELECT MAX(time_key) FROM DIM_TIME)
            ORDER BY h.hero_id, d.day_offset;
            """,
            conn,
        )
        snap_df = pd.read_sql_query(
            """
            SELECT t.snapshot_date, p.patch_version, COUNT(*) AS hero_count,
                   SUM(f.pick_count) AS total_picks, AVG(f.win_rate) AS avg_win_rate
            FROM FACT_HERO_PERFORMANCE f
            JOIN DIM_TIME  t ON f.time_key  = t.time_key
            JOIN DIM_PATCH p ON f.patch_key = p.patch_key
            GROUP BY t.snapshot_date, p.patch_version
            ORDER BY t.snapshot_date;
            """,
            conn,
        )

    snap_date = str(df["snapshot_date"].iloc[0])
    patch_ver = str(df["patch_version"].iloc[0])
    source_note = (
        f"Sumber: OpenDota Public API (/heroStats & /constants/patch) | "
        f"Snapshot: {snap_date} | Patch Aktif: {patch_ver} | Diolah melalui SQLite Data Warehouse"
    )

    saved_files: list[str] = []

    # -------------------------------------------------------------------------
    # Grafik 1: Top 10 Hero Berdasarkan Pick Count
    # -------------------------------------------------------------------------
    top10_pick = df.sort_values("pick_count", ascending=False).head(10).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    bar_colors = [ATTR_COLORS.get(a, "#34495e") for a in top10_pick["primary_attribute"]]
    bars = ax.barh(top10_pick["hero_name"], top10_pick["pick_count"], color=bar_colors, edgecolor="#2c3e50", height=0.68)

    max_pick = float(top10_pick["pick_count"].max())
    ax.set_xlim(0, max_pick * 1.44)
    for bar, (_, row) in zip(bars, top10_pick.iterrows()):
        ax.text(
            bar.get_width() + max_pick * 0.015,
            bar.get_y() + bar.get_height() / 2,
            f"{int(row['pick_count']):,}  (PR: {row['pick_rate']:.1f}% | WR: {row['win_rate']:.1f}%)",
            va="center",
            fontsize=8.6,
            color="#222222",
            fontweight="bold",
        )

    ax.set_title(f"Top 10 Hero Dota 2 Berdasarkan Pick Count (Patch {patch_ver})", pad=14)
    ax.set_xlabel("Jumlah Pemilihan Publik (Pick Count - Jendela 7 Hari)")
    ax.set_ylabel("Nama Hero")
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))

    # Legenda atribut
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in ATTR_COLORS.values()]
    ax.legend(handles, ATTR_COLORS.keys(), title="Atribut Primer", loc="lower right", frameon=True)

    fig.tight_layout(rect=[0, 0.03, 1, 1])
    _add_source_footer(fig, source_note)
    out1 = VISUALIZATIONS_DIR / "01_top10_pick_count.png"
    fig.savefig(out1)
    plt.close(fig)
    saved_files.append(str(out1))

    # -------------------------------------------------------------------------
    # Grafik 2: Top 10 Hero Berdasarkan Win Rate
    # -------------------------------------------------------------------------
    top10_wr = df.sort_values("win_rate", ascending=False).head(10).iloc[::-1]
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    bar_colors = [QUADRANT_COLORS.get(q, "#2166ac") for q in top10_wr["meta_quadrant"]]
    bars = ax.barh(top10_wr["hero_name"], top10_wr["win_rate"], color=bar_colors, edgecolor="#2c3e50", height=0.68)

    ax.axvline(50.0, color="#c0392b", linestyle="--", linewidth=1.4, label="Garis Keseimbangan (50%)")
    min_x = max(45.0, float(top10_wr["win_rate"].min()) - 4.0)
    max_x = float(top10_wr["win_rate"].max()) + 4.8
    ax.set_xlim(min_x, max_x)

    for bar, (_, row) in zip(bars, top10_wr.iterrows()):
        ax.text(
            bar.get_width() + 0.18,
            bar.get_y() + bar.get_height() / 2,
            f"{row['win_rate']:.2f}%  (Pick: {int(row['pick_count']):,})",
            va="center",
            fontsize=8.8,
            color="#222222",
            fontweight="bold",
        )

    ax.set_title(f"Top 10 Hero Dota 2 Berdasarkan Win Rate (Patch {patch_ver})", pad=14)
    ax.set_xlabel("Win Rate (%)")
    ax.set_ylabel("Nama Hero")

    q_handles = [
        plt.Rectangle((0, 0), 1, 1, color=QUADRANT_COLORS["Meta Dominant"]),
        plt.Rectangle((0, 0), 1, 1, color=QUADRANT_COLORS["Hidden Gem / Specialist"]),
        plt.Line2D([0], [0], color="#c0392b", linestyle="--", linewidth=1.4),
    ]
    ax.legend(
        q_handles,
        ["Meta Dominant (Pick >= Median)", "Hidden Gem / Specialist (Pick < Median)", "Garis Keseimbangan 50%"],
        loc="lower right",
        frameon=True,
    )

    fig.tight_layout(rect=[0, 0.03, 1, 1])
    _add_source_footer(fig, source_note)
    out2 = VISUALIZATIONS_DIR / "02_top10_win_rate.png"
    fig.savefig(out2)
    plt.close(fig)
    saved_files.append(str(out2))

    # -------------------------------------------------------------------------
    # Grafik 3: Perbandingan Pick Rate dan Win Rate (Top 15 Hero Terpopuler)
    # -------------------------------------------------------------------------
    top15 = df.sort_values("pick_count", ascending=False).head(15)
    fig, ax1 = plt.subplots(figsize=(12, 6.4))
    x = np.arange(len(top15))
    bars = ax1.bar(
        x,
        top15["pick_rate"],
        width=0.58,
        color="#3b82f6",
        alpha=0.82,
        edgecolor="#1d4ed8",
        label="Pick Rate (%)",
    )
    ax1.set_ylabel("Pick Rate (%)", color="#1d4ed8")
    ax1.tick_params(axis="y", labelcolor="#1d4ed8")
    ax1.set_xticks(x)
    ax1.set_xticklabels(top15["hero_name"], rotation=35, ha="right")
    ax1.set_ylim(0, float(top15["pick_rate"].max()) * 1.22)

    for bar, pr in zip(bars, top15["pick_rate"]):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            1.4,
            f"{pr:.1f}%",
            ha="center",
            va="bottom",
            fontsize=7.8,
            color="white",
            fontweight="bold",
        )

    ax2 = ax1.twinx()
    ax2.plot(
        x,
        top15["win_rate"],
        color="#dc2626",
        marker="o",
        linewidth=2.3,
        markersize=7,
        label="Win Rate (%)",
    )
    ax2.axhline(50.0, color="#6b7280", linestyle="--", linewidth=1.2, label="Ambang Win Rate 50%")
    ax2.set_ylabel("Win Rate (%)", color="#b91c1c")
    ax2.tick_params(axis="y", labelcolor="#b91c1c")
    wr_min = min(44.0, float(top15["win_rate"].min()) - 2.0)
    wr_max = max(56.5, float(top15["win_rate"].max()) + 2.5)
    ax2.set_ylim(wr_min, wr_max)
    ax2.grid(False)

    for xi, wr in zip(x, top15["win_rate"]):
        ax2.annotate(
            f"{wr:.1f}%",
            (xi, wr),
            textcoords="offset points",
            xytext=(0, 9),
            ha="center",
            fontsize=8,
            color="#991b1b",
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", fc="white", ec="none", alpha=0.8),
        )

    ax1.set_title(
        f"Perbandingan Pick Rate dan Win Rate pada 15 Hero Terpopuler (Patch {patch_ver})",
        pad=14,
    )
    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, loc="upper right", frameon=True)

    fig.tight_layout(rect=[0, 0.03, 1, 1])
    _add_source_footer(fig, source_note)
    out3 = VISUALIZATIONS_DIR / "03_pick_rate_vs_win_rate_comparison.png"
    fig.savefig(out3)
    plt.close(fig)
    saved_files.append(str(out3))

    # -------------------------------------------------------------------------
    # Grafik 4: Scatter Plot Popularitas vs Efektivitas (4 Kuadran Meta)
    # -------------------------------------------------------------------------
    med_pr = float(df["pick_rate"].median())
    pearson_r = float(df["pick_rate"].corr(df["win_rate"]))

    fig, ax = plt.subplots(figsize=(11.8, 7.8))
    for quadrant, color in QUADRANT_COLORS.items():
        sub = df[df["meta_quadrant"] == quadrant]
        ax.scatter(
            sub["pick_rate"],
            sub["win_rate"],
            s=np.clip(sub["pick_count"] / 8000.0, 35, 280),
            color=color,
            alpha=0.78,
            edgecolors="#1f2937",
            linewidth=0.7,
            label=f"{quadrant} (n={len(sub)})",
        )

    ax.axvline(med_pr, color="#374151", linestyle="--", linewidth=1.2)
    ax.axhline(50.0, color="#374151", linestyle="--", linewidth=1.2)

    # Anotasi hero representatif dengan offset khusus agar bebas tumpang tindih
    annotate_candidates = pd.concat(
        [
            df.sort_values("pick_count", ascending=False).head(5),
            df.sort_values("win_rate", ascending=False).head(4),
            df.sort_values("win_rate", ascending=True).head(3),
            df[df["meta_quadrant"] == "Popular Underperformer"].sort_values("pick_count", ascending=False).head(3),
        ]
    ).drop_duplicates(subset=["hero_id"])

    custom_offsets = {
        "Wraith King": (-72, 6),
        "Abaddon": (8, 5),
        "Riki": (8, -12),
        "Phantom Assassin": (10, 12),
        "Earthshaker": (-82, 4),
        "Sniper": (10, -12),
        "Pudge": (-48, 12),
        "Lion": (8, 8),
        "Rubick": (8, 6),
        "Meepo": (8, 4),
        "Nature's Prophet": (8, 4),
        "Lina": (8, 4),
        "Huskar": (-52, -10),
    }

    for _, row in annotate_candidates.iterrows():
        hname = str(row["hero_name"])
        offset = custom_offsets.get(hname, (6, 5))
        ax.annotate(
            hname,
            (row["pick_rate"], row["win_rate"]),
            textcoords="offset points",
            xytext=offset,
            fontsize=8.1,
            fontweight="bold",
            color="#111827",
            arrowprops=dict(arrowstyle="-", color="#6b7280", lw=0.7, alpha=0.8),
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#d1d5db", alpha=0.88),
        )

    # Label kuadran
    x_max = float(df["pick_rate"].max())
    y_max = float(df["win_rate"].max())
    y_min = float(df["win_rate"].min())
    ax.set_xlim(0, x_max + 2.0)
    ax.text(x_max + 1.5, y_max + 0.85, "KUADRAN I: META DOMINANT", ha="right", fontsize=8.5, fontweight="bold", color=QUADRANT_COLORS["Meta Dominant"])
    ax.text(0.4, y_max + 0.85, "KUADRAN II: HIDDEN GEM", ha="left", fontsize=8.5, fontweight="bold", color=QUADRANT_COLORS["Hidden Gem / Specialist"])
    ax.text(x_max + 1.5, y_min - 0.9, "KUADRAN IV: POPULAR UNDERPERFORMER", ha="right", fontsize=8.5, fontweight="bold", color=QUADRANT_COLORS["Popular Underperformer"])
    ax.text(0.4, y_min - 0.9, "KUADRAN III: NICHE / OUT-OF-META", ha="left", fontsize=8.5, fontweight="bold", color=QUADRANT_COLORS["Niche / Out-of-Meta"])

    ax.set_ylim(y_min - 1.6, y_max + 1.7)
    ax.set_title(
        f"Pemetaan Popularitas (Pick Rate) vs Efektivitas (Win Rate) Hero Dota 2\n"
        f"Pearson r = {pearson_r:.4f} | Median Pick Rate = {med_pr:.2f}% | Ukuran Titik = Volume Pick",
        pad=12,
    )
    ax.set_xlabel("Popularitas — Pick Rate (%)", labelpad=8)
    ax.set_ylabel("Efektivitas — Win Rate (%)")
    ax.legend(title="Kuadran Meta", loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=2, frameon=True)

    fig.tight_layout(rect=[0, 0.05, 1, 1])
    _add_source_footer(fig, source_note)
    out4 = VISUALIZATIONS_DIR / "04_scatter_popularity_vs_effectiveness.png"
    fig.savefig(out4)
    plt.close(fig)
    saved_files.append(str(out4))

    # -------------------------------------------------------------------------
    # Grafik 5: Perubahan Performa Berdasarkan Tren Harian API & Status Snapshot
    # -------------------------------------------------------------------------
    top5_ids = df.sort_values("pick_count", ascending=False).head(5)["hero_id"].tolist()
    full_trend = trend_df[(trend_df["hero_id"].isin(top5_ids)) & (trend_df["is_partial_day"] == 0)].copy()

    fig, (ax_left, ax_right) = plt.subplots(1, 2, figsize=(13.2, 5.8), gridspec_kw={"width_ratios": [2.2, 1.1]})
    palette = sns.color_palette("tab10", n_colors=len(top5_ids))

    for color, hid in zip(palette, top5_ids):
        sub = full_trend[full_trend["hero_id"] == hid].sort_values("trend_date")
        if sub.empty:
            continue
        hero_label = str(sub["hero_name"].iloc[0])
        ax_left.plot(
            sub["trend_date"],
            sub["daily_win_rate"],
            marker="o",
            linewidth=2.2,
            markersize=6,
            color=color,
            label=hero_label,
        )

    ax_left.axhline(50.0, color="#6b7280", linestyle="--", linewidth=1.1, label="Ambang 50%")
    ax_left.set_title(f"A. Tren Win Rate Harian 6 Hari Penuh (Asli API - Patch {patch_ver})", fontsize=11.5)
    ax_left.set_xlabel("Tanggal Observasi Harian (UTC, Tidak Termasuk Hari Parsial)")
    ax_left.set_ylabel("Daily Win Rate (%)")
    ax_left.tick_params(axis="x", rotation=25)
    ax_left.legend(loc="best", frameon=True, fontsize=8.5)

    # Panel kanan: Status akumulasi snapshot mandiri di DIM_TIME
    ax_right.bar(
        snap_df["snapshot_date"].astype(str),
        snap_df["hero_count"],
        color="#0f766e",
        width=0.45,
        edgecolor="#134e4a",
    )
    for idx, row in snap_df.iterrows():
        ax_right.text(
            idx,
            row["hero_count"] + 3,
            f"{int(row['hero_count'])} hero\nPatch {row['patch_version']}\nAvg WR: {row['avg_win_rate']:.2f}%",
            ha="center",
            va="bottom",
            fontsize=8.5,
            fontweight="bold",
        )
    ax_right.set_ylim(0, max(160, float(snap_df["hero_count"].max()) * 1.32))
    ax_right.set_title("B. Status Akumulasi Snapshot Mandiri", fontsize=11.5)
    ax_right.set_xlabel("Tanggal Snapshot di DIM_TIME")
    ax_right.set_ylabel("Jumlah Hero Terekam")
    ax_right.tick_params(axis="x", rotation=15)

    fig.suptitle(
        "Dinamika Performa Hero: Pemisahan Tren 6-Hari Bawaan API vs Akumulasi Snapshot Berkala",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])
    _add_source_footer(
        fig,
        f"Sumber: OpenDota API (Snapshot {snap_date}, Patch {patch_ver}) | Panel A: tren 6-hari bawaan API; Panel B: snapshot koleksi ETL.",
    )
    out5 = VISUALIZATIONS_DIR / "05_snapshot_trend_meta_dynamics.png"
    fig.savefig(out5)
    plt.close(fig)
    saved_files.append(str(out5))

    # -------------------------------------------------------------------------
    # Grafik 6: Perbandingan Performa Berdasarkan Atribut Primer & Primary Role
    # -------------------------------------------------------------------------
    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(13.0, 5.8))

    attr_order = (
        df.groupby("primary_attribute")["win_rate"]
        .median()
        .sort_values(ascending=False)
        .index.tolist()
    )
    sns.boxplot(
        data=df,
        x="primary_attribute",
        y="win_rate",
        hue="primary_attribute",
        order=attr_order,
        palette=ATTR_COLORS,
        legend=False,
        ax=ax_a,
        width=0.55,
    )
    sns.stripplot(
        data=df,
        x="primary_attribute",
        y="win_rate",
        order=attr_order,
        color="#1f2937",
        alpha=0.45,
        size=4,
        ax=ax_a,
    )
    ax_a.axhline(50.0, color="#c0392b", linestyle="--", linewidth=1.2)
    ax_a.set_title("A. Distribusi Win Rate per Atribut Primer", fontsize=11.5)
    ax_a.set_xlabel("Atribut Primer")
    ax_a.set_ylabel("Win Rate (%)")

    role_agg = (
        df.groupby("primary_role", as_index=False)
        .agg(avg_win_rate=("win_rate", "mean"), hero_count=("hero_id", "count"))
        .sort_values("avg_win_rate", ascending=True)
    )
    role_colors = ["#1b7837" if wr >= 50.0 else "#d95f02" for wr in role_agg["avg_win_rate"]]
    bars_r = ax_b.barh(role_agg["primary_role"], role_agg["avg_win_rate"], color=role_colors, edgecolor="#2c3e50", height=0.62)
    ax_b.axvline(50.0, color="#c0392b", linestyle="--", linewidth=1.2)
    ax_b.set_xlim(
        min(46.0, float(role_agg["avg_win_rate"].min()) - 1.5),
        max(54.0, float(role_agg["avg_win_rate"].max()) + 2.2),
    )
    for bar, (_, r) in zip(bars_r, role_agg.iterrows()):
        ax_b.text(
            bar.get_width() + 0.12,
            bar.get_y() + bar.get_height() / 2,
            f"{r['avg_win_rate']:.2f}% (n={int(r['hero_count'])})",
            va="center",
            fontsize=8.5,
            fontweight="bold",
        )
    ax_b.set_title("B. Rata-rata Win Rate per Peran Utama (Primary Role)", fontsize=11.5)
    ax_b.set_xlabel("Rata-rata Win Rate (%)")
    ax_b.set_ylabel("Peran Utama Hero")

    fig.suptitle(
        f"Analisis Performa Hero Berdasarkan Karakteristik Atribut dan Peran (Patch {patch_ver})",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])
    _add_source_footer(fig, source_note)
    out6 = VISUALIZATIONS_DIR / "06_performance_by_attribute_and_role.png"
    fig.savefig(out6)
    plt.close(fig)
    saved_files.append(str(out6))

    logger.info("Visualisasi selesai: %d grafik PNG tersimpan di %s", len(saved_files), VISUALIZATIONS_DIR)
    return saved_files


if __name__ == "__main__":
    files = generate_visualizations()
    print("Generated charts:", files)
