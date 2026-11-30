"""Modul Ekstraksi Data dari OpenDota Public API.

Mengambil data telemetri publik non-OLTP dari OpenDota API (/heroStats,
/constants/patch, dan /metadata) dengan penanganan timeout, retry backoff,
pemantauan rate limit, serta penyimpanan mentah (raw JSON + snapshot harian).
"""

from __future__ import annotations

import json
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import requests

from src.config import (
    API_BACKOFF_SECONDS,
    API_MAX_RETRIES,
    API_MIN_REQUEST_INTERVAL,
    API_TIMEOUT_SECONDS,
    ENDPOINTS,
    HEROES_RAW_JSON,
    METADATA_RAW_JSON,
    OPENDOTA_API_KEY,
    PATCHES_RAW_JSON,
    RAW_SNAPSHOTS_DIR,
    ensure_directories,
    setup_logging,
)

WIB_TZ = timezone(timedelta(hours=7))


class OpenDotaAPIError(RuntimeError):
    """Error khusus saat pengambilan data dari OpenDota Public API gagal."""


class OpenDotaClient:
    """HTTP client ramah rate-limit untuk mengakses OpenDota Public API."""

    def __init__(
        self,
        timeout: int = API_TIMEOUT_SECONDS,
        max_retries: int = API_MAX_RETRIES,
        backoff_seconds: float = API_BACKOFF_SECONDS,
        min_interval: float = API_MIN_REQUEST_INTERVAL,
    ) -> None:
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_seconds = backoff_seconds
        self.min_interval = min_interval
        self._last_request_ts: float = 0.0
        self.logger = setup_logging()
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
                "User-Agent": "OpenDotaHeroAnalytics-UTS/1.0 (Academic Research Pipeline)",
            }
        )

    def _respect_rate_limit(self) -> None:
        """Menjaga jarak minimal antar-permintaan agar tidak melanggar rate limit."""
        elapsed = time.monotonic() - self._last_request_ts
        if self._last_request_ts > 0 and elapsed < self.min_interval:
            sleep_for = self.min_interval - elapsed
            time.sleep(sleep_for)

    def get_json(self, url: str) -> tuple[Any, dict[str, str]]:
        """Mengambil payload JSON dari endpoint dengan retry & backoff."""
        params: dict[str, str] = {}
        if OPENDOTA_API_KEY:
            params["api_key"] = OPENDOTA_API_KEY

        last_error: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            self._respect_rate_limit()
            try:
                self.logger.info("Request [%d/%d] GET %s", attempt, self.max_retries, url)
                response = self.session.get(url, params=params, timeout=self.timeout)
                self._last_request_ts = time.monotonic()

                rem_min = response.headers.get("X-Rate-Limit-Remaining-Minute", "N/A")
                rem_day = response.headers.get("X-Rate-Limit-Remaining-Day", "N/A")
                self.logger.info(
                    "Response %d | RateLimit remaining: minute=%s, day=%s",
                    response.status_code,
                    rem_min,
                    rem_day,
                )

                if response.status_code == 429:
                    retry_after = float(
                        response.headers.get("Retry-After", self.backoff_seconds * attempt)
                    )
                    self.logger.warning(
                        "HTTP 429 Rate limit tercapai. Menunggu %.1f detik sebelum retry.",
                        retry_after,
                    )
                    time.sleep(retry_after)
                    continue

                if 500 <= response.status_code < 600:
                    wait_sec = self.backoff_seconds * (2 ** (attempt - 1))
                    self.logger.warning(
                        "Server error HTTP %d. Retry dalam %.1f detik.",
                        response.status_code,
                        wait_sec,
                    )
                    time.sleep(wait_sec)
                    continue

                response.raise_for_status()
                payload = response.json()
                rate_meta = {
                    "status_code": str(response.status_code),
                    "rate_limit_remaining_minute": rem_min,
                    "rate_limit_remaining_day": rem_day,
                    "server_date": response.headers.get("Date", ""),
                }
                return payload, rate_meta

            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                wait_sec = self.backoff_seconds * (2 ** (attempt - 1))
                self.logger.warning(
                    "Percobaan %d gagal (%s). Retry dalam %.1f detik.",
                    attempt,
                    exc,
                    wait_sec,
                )
                if attempt < self.max_retries:
                    time.sleep(wait_sec)

        raise OpenDotaAPIError(
            f"Gagal mengambil data dari {url} setelah {self.max_retries} percobaan: {last_error}"
        )


def _save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)


def extract_all(use_cached_raw: bool = False) -> dict[str, Any]:
    """Menjalankan ekstraksi lengkap endpoint OpenDota dan menyimpan raw JSON.

    Args:
        use_cached_raw: Jika True, membaca file raw lokal tanpa memanggil API
            (berguna untuk pengujian offline/reproducibility).

    Returns:
        Ringkasan hasil ekstraksi beserta payload data mentah.
    """
    ensure_directories()
    logger = setup_logging()

    if use_cached_raw and HEROES_RAW_JSON.exists() and PATCHES_RAW_JSON.exists():
        logger.info("Mode offline/cached aktif: membaca data mentah dari %s", HEROES_RAW_JSON)
        heroes_doc = json.loads(HEROES_RAW_JSON.read_text(encoding="utf-8"))
        patches_doc = json.loads(PATCHES_RAW_JSON.read_text(encoding="utf-8"))
        metadata_doc = (
            json.loads(METADATA_RAW_JSON.read_text(encoding="utf-8"))
            if METADATA_RAW_JSON.exists()
            else {}
        )
        return {
            "extracted_at_utc": heroes_doc["extraction_metadata"]["extracted_at_utc"],
            "snapshot_date": heroes_doc["extraction_metadata"]["snapshot_date"],
            "heroes_data": heroes_doc["data"],
            "patches_data": patches_doc["data"],
            "metadata": metadata_doc,
            "source": "cached_raw",
        }

    client = OpenDotaClient()
    now_utc = datetime.now(timezone.utc)
    now_wib = now_utc.astimezone(WIB_TZ)
    extracted_at_utc = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    extracted_at_wib = now_wib.strftime("%Y-%m-%dT%H:%M:%S+07:00")
    snapshot_date = now_utc.strftime("%Y-%m-%d")
    snapshot_tag = now_utc.strftime("%Y%m%d")

    logger.info("=== MULAI EKSTRAKSI OPENDOTA PUBLIC API (%s) ===", extracted_at_utc)

    heroes_payload, heroes_rate = client.get_json(ENDPOINTS["hero_stats"])
    if not isinstance(heroes_payload, list) or len(heroes_payload) == 0:
        raise OpenDotaAPIError("Payload /heroStats tidak valid atau kosong.")

    patches_payload, patches_rate = client.get_json(ENDPOINTS["patches"])
    if not isinstance(patches_payload, list) or len(patches_payload) == 0:
        raise OpenDotaAPIError("Payload /constants/patch tidak valid atau kosong.")

    metadata_payload, metadata_rate = client.get_json(ENDPOINTS["metadata"])

    heroes_envelope = {
        "extraction_metadata": {
            "source_endpoint": ENDPOINTS["hero_stats"],
            "extracted_at_utc": extracted_at_utc,
            "extracted_at_wib": extracted_at_wib,
            "snapshot_date": snapshot_date,
            "record_count": len(heroes_payload),
            "http_metadata": heroes_rate,
        },
        "data": heroes_payload,
    }

    patches_envelope = {
        "extraction_metadata": {
            "source_endpoint": ENDPOINTS["patches"],
            "extracted_at_utc": extracted_at_utc,
            "extracted_at_wib": extracted_at_wib,
            "snapshot_date": snapshot_date,
            "record_count": len(patches_payload),
            "http_metadata": patches_rate,
        },
        "data": patches_payload,
    }

    metadata_envelope = {
        "extraction_metadata": {
            "source_endpoint": ENDPOINTS["metadata"],
            "extracted_at_utc": extracted_at_utc,
            "extracted_at_wib": extracted_at_wib,
            "http_metadata": metadata_rate,
        },
        "data": metadata_payload,
    }

    # Simpan raw utama
    _save_json(HEROES_RAW_JSON, heroes_envelope)
    _save_json(PATCHES_RAW_JSON, patches_envelope)
    _save_json(METADATA_RAW_JSON, metadata_envelope)

    # Arsipkan snapshot mentah harian agar historis raw tetap terjaga
    snapshot_raw_path = RAW_SNAPSHOTS_DIR / f"heroes_raw_{snapshot_tag}.json"
    _save_json(snapshot_raw_path, heroes_envelope)

    logger.info(
        "Ekstraksi selesai: %d hero, %d patch tersimpan di data/raw/ dan %s",
        len(heroes_payload),
        len(patches_payload),
        snapshot_raw_path.name,
    )

    return {
        "extracted_at_utc": extracted_at_utc,
        "extracted_at_wib": extracted_at_wib,
        "snapshot_date": snapshot_date,
        "heroes_data": heroes_payload,
        "patches_data": patches_payload,
        "metadata": metadata_payload,
        "rate_headers": heroes_rate,
        "raw_snapshot_path": str(snapshot_raw_path),
        "source": "live_api",
    }


if __name__ == "__main__":
    result = extract_all(use_cached_raw=False)
    print(
        f"Extracted {len(result['heroes_data'])} heroes and "
        f"{len(result['patches_data'])} patches at {result['extracted_at_utc']}"
    )
