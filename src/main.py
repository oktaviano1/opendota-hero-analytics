"""Entrypoint Utama Pipeline ETL End-to-End OpenDota Hero Analytics.

Alur eksekusi:
OpenDota Public API -> Extract (Raw JSON) -> Transform & Cleaning (CSV)
-> Validate -> Load SQLite Data Warehouse -> Analysis -> Visualization
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from typing import Any

from src.analysis import run_analysis
from src.config import REPORTS_DIR, setup_logging
from src.extract import extract_all
from src.load import load_warehouse
from src.transform import transform_all
from src.validate import validate_datasets
from src.visualization import generate_visualizations


def run_pipeline(
    use_cached_raw: bool = False,
    skip_analysis: bool = False,
    skip_viz: bool = False,
) -> dict[str, Any]:
    """Menjalankan keseluruhan pipeline ETL, analisis, dan visualisasi."""
    logger = setup_logging()
    started = time.perf_counter()
    logger.info("==============================================================")
    logger.info("MULAI PIPELINE ETL OPENDOTA HERO ANALYTICS")
    logger.info("==============================================================")

    # Tahap 1: Ekstraksi
    ext = extract_all(use_cached_raw=use_cached_raw)

    # Tahap 2: Cleaning & Transformasi
    trn = transform_all(extraction_result=ext)

    # Tahap 3: Validasi Data
    val = validate_datasets(
        heroes_clean=trn["heroes_clean"],
        hero_performance=trn["hero_performance"],
        hero_snapshot=trn["hero_snapshot"],
        patch_reference=trn["patch_reference"],
        hero_daily_trend=trn["hero_daily_trend"],
    )

    # Tahap 4: Loading ke SQLite Data Warehouse
    ld = load_warehouse(
        heroes_clean=trn["heroes_clean"],
        hero_performance=trn["hero_performance"],
        patch_reference=trn["patch_reference"],
        hero_daily_trend=trn["hero_daily_trend"],
    )

    # Tahap 5: Analisis Data Warehouse
    analysis_summary = None if skip_analysis else run_analysis()

    # Tahap 6: Visualisasi PNG
    charts = [] if skip_viz else generate_visualizations()

    elapsed = round(time.perf_counter() - started, 2)
    run_report = {
        "status": "SUCCESS",
        "elapsed_seconds": elapsed,
        "source_mode": ext["source"],
        "snapshot_date": ext["snapshot_date"],
        "extracted_at_utc": ext["extracted_at_utc"],
        "active_patch": trn["active_patch"]["patch_version"],
        "validation_passed": f"{val['passed_checks']}/{val['total_checks']}",
        "warehouse_table_counts": ld["table_counts"],
        "charts_generated": len(charts),
        "chart_files": charts,
    }

    (REPORTS_DIR / "last_pipeline_run.json").write_text(
        json.dumps(run_report, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    logger.info("PIPELINE SELESAI SUKSES dalam %.2f detik | %s", elapsed, ld["table_counts"])
    return {
        "run_report": run_report,
        "data_quality": trn["data_quality_report"],
        "validation": val,
        "warehouse": ld,
        "analysis": analysis_summary,
        "charts": charts,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Pipeline ETL & Analisis Meta Hero Dota 2 (OpenDota Public API)"
    )
    parser.add_argument(
        "--cached-raw",
        action="store_true",
        help="Gunakan file raw JSON lokal tanpa melakukan panggilan ulang ke OpenDota API.",
    )
    parser.add_argument(
        "--skip-analysis",
        action="store_true",
        help="Lewati tahap pembuatan ringkasan analisis.",
    )
    parser.add_argument(
        "--skip-viz",
        action="store_true",
        help="Lewati tahap pembuatan grafik visualisasi PNG.",
    )
    args = parser.parse_args(argv)

    try:
        result = run_pipeline(
            use_cached_raw=args.cached_raw,
            skip_analysis=args.skip_analysis,
            skip_viz=args.skip_viz,
        )
        print(json.dumps(result["run_report"], ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        logger = setup_logging()
        logger.exception("Pipeline ETL gagal dengan error: %s", exc)
        print(f"ERROR: Pipeline gagal -> {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
