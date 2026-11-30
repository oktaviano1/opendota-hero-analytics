"""Menghasilkan diagram Arsitektur Sistem dan Star Schema beresolusi tinggi untuk Bab III."""

from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT_DIR = Path(__file__).resolve().parent.parent / "documentation" / "screenshots"


def draw_box(ax, x, y, w, h, title, body, fc="#eff6ff", ec="#1d4ed8", title_bg="#1d4ed8"):
    box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04", fc=fc, ec=ec, lw=1.6)
    ax.add_patch(box)
    hdr_h = h * 0.28 if "\n" in body else h * 0.36
    hdr = FancyBboxPatch((x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0.02,rounding_size=0.03", fc=title_bg, ec=ec, lw=1.2)
    ax.add_patch(hdr)
    ax.text(x + w / 2, y + h - hdr_h / 2, title, ha="center", va="center", color="white", fontsize=9.5, fontweight="bold")
    ax.text(x + w / 2, y + (h - hdr_h) / 2, body, ha="center", va="center", color="#111827", fontsize=8.3, linespacing=1.35)


def make_architecture_diagram() -> Path:
    fig, ax = plt.subplots(figsize=(12, 5.2), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(6.0, 4.88, "Arsitektur Pipeline ETL & Data Warehouse OpenDota Hero Analytics",
            ha="center", va="center", fontsize=13, fontweight="bold", color="#0f172a")

    # Top orchestrator bar
    draw_box(ax, 3.0, 3.65, 6.0, 0.85, "GitHub Actions Orchestrator (.github/workflows/etl.yml)",
             "Jadwal Cron Harian: 01:00 UTC (08:00 WIB) + Manual workflow_dispatch | pytest + Artifact Upload",
             fc="#fefce8", ec="#b45309", title_bg="#b45309")

    # Main pipeline boxes
    y0, h0, w0 = 1.15, 1.85, 2.0
    xs = [0.25, 2.6, 4.95, 7.3, 9.65]
    draw_box(ax, xs[0], y0, w0, h0, "1. Sumber Non-OLTP",
             "OpenDota Public API\n• /api/heroStats\n• /constants/patch\n• /api/metadata\n(60 req/m, 3000/hari)",
             fc="#f0f9ff", ec="#0369a1", title_bg="#0369a1")
    draw_box(ax, xs[1], y0, w0, h0, "2. Extract & Raw",
             "src/extract.py\nRetry Backoff + RateLimit\n→ data/raw/*.json\n→ raw/snapshots/",
             fc="#eef2ff", ec="#4338ca", title_bg="#4338ca")
    draw_box(ax, xs[2], y0, w0, h0, "3. Clean & Validate",
             "src/transform.py\nsrc/validate.py (18 cek)\n→ 5 Processed CSV\n→ Data Quality Report",
             fc="#f0fdf4", ec="#15803d", title_bg="#15803d")
    draw_box(ax, xs[3], y0, w0, h0, "4. Data Warehouse",
             "src/load.py (Idempoten)\nSQLite Star Schema\n• DIM_HERO, TIME, PATCH\n• FACT_PERFORMANCE\n• FACT_DAILY_TREND",
             fc="#fdf4ff", ec="#7e22ce", title_bg="#7e22ce")
    draw_box(ax, xs[4], y0, w0, h0, "5. BI & Visualisasi",
             "src/analysis.py\nsrc/visualization.py\n→ 6 Grafik PNG 300 DPI\n→ Ringkasan KPI & Kuadran",
             fc="#fff7ed", ec="#c2410c", title_bg="#c2410c")

    # Arrows between stages
    for i in range(4):
        ax.annotate("", xy=(xs[i + 1] - 0.04, y0 + h0 / 2), xytext=(xs[i] + w0 + 0.04, y0 + h0 / 2),
                    arrowprops=dict(arrowstyle="->,head_width=0.35,head_length=0.4", lw=2.0, color="#334155"))

    # Dashed trigger arrows from GitHub Actions
    for target_x in [xs[1] + w0 / 2, xs[2] + w0 / 2, xs[3] + w0 / 2]:
        ax.annotate("", xy=(target_x, y0 + h0 + 0.05), xytext=(6.0, 3.62),
                    arrowprops=dict(arrowstyle="->,head_width=0.25", lw=1.3, ls="--", color="#b45309"))

    ax.text(6.0, 0.38, "Sumber: Perancangan Arsitektur Proyek UTS Penambangan dan Pengolahan Data (2026)",
            ha="center", va="center", fontsize=8.5, style="italic", color="#475569")

    out = OUT_DIR / "diagram_arsitektur_sistem.png"
    fig.tight_layout()
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return out


def make_star_schema_diagram() -> Path:
    fig, ax = plt.subplots(figsize=(11.8, 6.8), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7.0)
    ax.axis("off")

    ax.text(6.0, 6.68, "Desain Star Schema Data Warehouse (database/warehouse.db)",
            ha="center", va="center", fontsize=13, fontweight="bold", color="#0f172a")

    # Center Fact Table
    draw_box(ax, 4.05, 2.15, 3.9, 3.55, "FACT_HERO_PERFORMANCE",
             "PK  performance_key (INTEGER)\nFK  hero_key -> DIM_HERO\nFK  time_key -> DIM_TIME\nFK  patch_key -> DIM_PATCH\n--------------------------------------\npick_count, win_count, loss_count\nwin_rate (%), pick_rate (%)\npro_pick, pro_win, pro_ban, pro_wr\nturbo_pick_count, turbo_win_count\neffectiveness_score, meta_quadrant\nUNIQUE(hero_key, time_key, patch_key)",
             fc="#faf5ff", ec="#6b21a8", title_bg="#6b21a8")

    # DIM_HERO (left)
    draw_box(ax, 0.2, 2.75, 3.1, 3.1, "DIM_HERO (127 Baris)",
             "PK  hero_key (INTEGER)\nUK  hero_id (INTEGER)\nhero_internal_name\nhero_name\nprimary_attribute (Str/Agi/Int/Uni)\nattack_type (Melee/Ranged)\nprimary_role, roles, role_count\nbase_health, base_mana, move_speed",
             fc="#eff6ff", ec="#1d4ed8", title_bg="#1d4ed8")

    # DIM_TIME (top right)
    draw_box(ax, 8.7, 4.15, 3.1, 2.05, "DIM_TIME (Kalender Snapshot)",
             "PK  time_key (YYYYMMDD)\nUK  snapshot_date (YYYY-MM-DD)\nday, month, year\nday_of_week, quarter",
             fc="#ecfdf5", ec="#047857", title_bg="#047857")

    # DIM_PATCH (bottom right)
    draw_box(ax, 8.7, 1.55, 3.1, 1.95, "DIM_PATCH (62 Versi Patch)",
             "PK  patch_key (INTEGER)\nUK  patch_id (INTEGER)\nUK  patch_version (mis. 7.42)\npatch_date (YYYY-MM-DD)",
             fc="#fff7ed", ec="#c2410c", title_bg="#c2410c")

    # Auxiliary FACT_HERO_DAILY_TREND (bottom left/center)
    draw_box(ax, 0.2, 0.45, 7.75, 1.3, "FACT_HERO_DAILY_TREND (Fakta Pendukung — 889 Baris Tren 7-Hari API)",
             "PK trend_key | FK hero_key, FK snapshot_time_key, FK patch_key\nday_offset (-6..0), trend_date, daily_pick_count, daily_win_count, daily_win_rate, is_partial_day",
             fc="#f0f9ff", ec="#0369a1", title_bg="#0369a1")

    # Connectors (1:N)
    arrow_kw = dict(arrowstyle="->,head_width=0.3,head_length=0.35", lw=1.8, color="#334155")
    ax.annotate("", xy=(4.12, 4.2), xytext=(3.38, 4.2), arrowprops=arrow_kw)
    ax.text(3.75, 4.42, "1 : N", ha="center", fontsize=8.5, fontweight="bold", color="#1e293b")

    ax.annotate("", xy=(7.88, 4.75), xytext=(8.62, 5.05), arrowprops=arrow_kw)
    ax.text(8.25, 5.15, "1 : N", ha="center", fontsize=8.5, fontweight="bold", color="#1e293b")

    ax.annotate("", xy=(7.88, 3.05), xytext=(8.62, 2.55), arrowprops=arrow_kw)
    ax.text(8.28, 3.05, "1 : N", ha="center", fontsize=8.5, fontweight="bold", color="#1e293b")

    ax.annotate("", xy=(1.8, 1.72), xytext=(1.8, 2.72), arrowprops=dict(arrowstyle="->,head_width=0.25", lw=1.4, ls="--", color="#0369a1"))
    ax.text(2.15, 2.22, "1 : N", ha="center", fontsize=8, fontweight="bold", color="#0369a1")

    ax.text(6.0, 0.14, "Sumber: Implementasi DDL data/warehouse/schema.sql (SQLite 3, PRAGMA foreign_keys = ON)",
            ha="center", va="center", fontsize=8.5, style="italic", color="#475569")

    out = OUT_DIR / "diagram_star_schema.png"
    fig.tight_layout()
    fig.savefig(out, facecolor="white")
    plt.close(fig)
    return out


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    p1 = make_architecture_diagram()
    p2 = make_star_schema_diagram()
    print("Generated diagrams:", p1, p2)
