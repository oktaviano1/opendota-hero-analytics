# FINAL DELIVERY — PROYEK UTS PENAMBANGAN DAN PENGOLAHAN DATA

**Judul Proyek:** Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)  
**Mahasiswa:** Abdillah Oktaviandra (`NIM: 2401010008`)  
**Institusi:** Politeknik Mardira Indonesia — Semester V, Tahun Akademik 2026–2027  
**Dosen Pengampu:** Raden Deden Ahmad Hidayat, M.Kom.  
**Repositori GitHub (Publik):** https://github.com/oktaviano1/opendota-hero-analytics  
**Bukti GitHub Actions Run #2 (Success):** https://github.com/oktaviano1/opendota-hero-analytics/actions/runs/46368166385  
**Lokasi Folder Utama Proyek:** `C:\Users\abdil\.gemini\antigravity\scratch\opendota-hero-analytics`  
**Tanggal Penyelesaian & Verifikasi:** 30 November 2026

---

## 1. Ringkasan Pekerjaan

Seluruh proyek Ujian Tengah Semester (UTS) telah diselesaikan 100% dari kondisi kosong (0%) hingga dipublikasikan ke GitHub, dieksekusi penuh di GitHub Actions, diuji otomatis, terdokumentasi, dan siap dikumpulkan:

1. **Industri & Proses Bisnis Spesifik (Non-Perkuliahan):** Industri Gim Daring (*Online Gaming Industry*, objek **Dota 2**) dengan proses bisnis *Game Balance & Metagame Analytics*.
2. **Sumber Data Non-OLTP Asli:** Ekstraksi langsung dari **OpenDota Public API** (`/api/heroStats`, `/api/constants/patch`, `/api/metadata`) menghasilkan **127 hero**, **62 versi patch** (terbaru **Patch 7.42**, rilis `2026-11-18`), dan **35.079.642** pemilihan publik (~**3.507.964** estimasi pertandingan 5v5).
3. **Data Cleaning & Kualitas Data Nyata:** Audit sebelum–sesudah *cleaning* menangani **82 nilai `null` pada `turn_rate`** (imputasi median `0,8` tanpa menghapus baris hero), `0` duplikasi `hero_id`, validasi `18/18` aturan integritas, serta dokumentasi keterbatasan `8_pick = 0` pada bracket Immortal.
4. **Data Warehouse Star Schema (SQLite):** `database/warehouse.db` dibangun dari `data/warehouse/schema.sql` (`PRAGMA foreign_keys = ON`) dengan tabel `DIM_HERO` (127), `DIM_TIME` (1), `DIM_PATCH` (62), `FACT_HERO_PERFORMANCE` (127), `FACT_HERO_DAILY_TREND` (889), `ETL_EXECUTION_LOG`, dan view `VW_HERO_PERFORMANCE_LATEST`, terverifikasi `0` pelanggaran *foreign key* dan lulus uji re-run idempoten.
5. **Keunikan Analitik & Visualisasi:** Pemetaan **4 Kuadran Popularitas vs Efektivitas** (*Meta Dominant*: 35, *Hidden Gem*: 18, *Popular Underperformer*: 29, *Niche*: 45; korelasi lemah Pearson `r = 0,3079`, Spearman `ρ = 0,3523`) serta pemisahan tegas antara tren 6-hari penuh bawaan API dan akumulasi snapshot berkala mandiri, divisualisasikan dalam **6 grafik PNG 300 DPI**.
6. **Otomatisasi Python, GitHub & GitHub Actions Terverifikasi Live:** Pipeline ETL modular (`src/`), `10/10 pytest` lulus, repositori publik aktif di `https://github.com/oktaviano1/opendota-hero-analytics`, dan **GitHub Actions Run #2 (`#46368166385`)** berhasil penuh (**Success**, `40s`, artefak `opendota-etl-snapshot-2` berukuran `1,97 MB`, auto-commit `3719092` dari `github-actions[bot]`), ditambah jadwal otomatis harian `01:00 UTC` (`08:00 WIB`).
7. **Dokumentasi, Screenshot Autentik & Laporan Akademik Lengkap:** 14 tangkapan layar bukti pengerjaan + 2 diagram arsitektur/Star Schema, serta laporan akademik lengkap atas nama **Abdillah Oktaviandra (NIM: 2401010008)** dalam format **DOCX** (`laporan_uts.docx`) dan **PDF** (`laporan_uts.pdf`) dengan Daftar Isi, Daftar Gambar, dan Daftar Tabel terbarui otomatis melalui Microsoft Word.

---

## 2. Daftar Lengkap File yang Dihasilkan dan Lokasinya

| Kategori | File | Lokasi Relatif | Status |
|---|---|---|---|
| **Laporan Akademik (DOCX)** | `laporan_uts.docx` | `laporan_uts.docx` | Selesai & Terverifikasi |
| **Laporan Akademik (PDF)** | `laporan_uts.pdf` | `laporan_uts.pdf` | Selesai & Terverifikasi |
| **Ringkasan Pengumpulan** | `FINAL_DELIVERY.md` | `FINAL_DELIVERY.md` | Selesai |
| **Konfigurasi Utama** | `README.md`, `requirements.txt`, `pytest.ini`, `.gitignore` | Root proyek | Selesai |
| **Source Code ETL Python** | `config.py`, `extract.py`, `transform.py`, `validate.py`, `load.py`, `analysis.py`, `visualization.py`, `main.py` | `src/` | Selesai & Teruji |
| **Skrip Pendukung** | `run_pipeline.py`, `capture_evidence_screenshots.py`, `generate_diagrams.py`, `generate_report_docx.py`, `convert_docx_to_pdf.ps1` | `scripts/` | Selesai & Teruji |
| **Pengujian Otomatis** | `test_pipeline.py` (10 test cases) | `tests/test_pipeline.py` | 10/10 Lulus (Lokal & CI) |
| **Dataset Mentah (Raw JSON)** | `heroes_raw.json`, `patches_raw.json`, `api_metadata_raw.json`, `snapshots/heroes_raw_20261130.json` | `data/raw/` | Selesai (Live API) |
| **Dataset Hasil Cleaning (CSV)** | `heroes_clean.csv`, `hero_performance.csv`, `hero_snapshot.csv`, `patch_reference.csv`, `hero_daily_trend.csv` | `data/processed/` | Selesai (5 CSV) |
| **SQL Schema & Database** | `schema.sql`, `warehouse.db` | `data/warehouse/schema.sql`, `database/warehouse.db` | Selesai & FK Valid |
| **Visualisasi PNG (300 DPI)** | `01_top10_pick_count.png` s.d. `06_performance_by_attribute_and_role.png` | `outputs/visualizations/` | 6/6 Terverifikasi Visual |
| **Laporan Kualitas & Analisis** | `data_quality_report.{json,md}`, `analysis_summary.{json,md}`, `last_pipeline_run.json`, `etl_pipeline.log` | `outputs/reports/`, `outputs/logs/` | Selesai |
| **Workflow GitHub Actions** | `etl.yml` (cron `0 1 * * *` UTC = 08:00 WIB + `workflow_dispatch`) | `.github/workflows/etl.yml` | **TERUJI SUCCESS DI CLOUD** |
| **Dokumentasi Teknis** | `PERENCANAAN_PROYEK.md`, `ARSITEKTUR.md`, `DATA_DICTIONARY.md`, `PENGUJIAN.md`, `DAFTAR_SCREENSHOT.md` | `documentation/` | Selesai |
| **Screenshot & Diagram** | 14 screenshot bukti + 2 diagram arsitektur & Star Schema | `documentation/screenshots/` | 16 PNG Terverifikasi |

---

## 3. Ringkasan Hasil Pengujian

- **Eksekusi Live ETL Lokal (`python -m src.main`):** **BERHASIL** (`exit code 0`, `HTTP 200` untuk 3 endpoint, `18/18` validasi lulus).
- **Eksekusi Ulang Idempoten (`python -m src.main --cached-raw`):** **BERHASIL** (`FACT_HERO_PERFORMANCE` tetap 127 baris, `0` duplikasi).
- **Pengujian Otomatis (`python -m pytest -v tests/test_pipeline.py`):** **BERHASIL** (`10 passed`).
- **Integritas Foreign Key SQLite (`PRAGMA foreign_key_check`):** **BERHASIL** (`0 violations`).
- **GitHub Actions Cloud Runner (Run #2, ID `#46368166385`):** **BERHASIL (SUCCESS)** — seluruh 9 langkah selesai dalam `40s`, artefak `opendota-etl-snapshot-2` (`1,97 MB`) terunggah, dan commit `3719092` otomatis tersimpan ke `main`.
- **Ekspor Laporan Word → PDF:** **BERHASIL** (Daftar Isi, Daftar Gambar, dan Daftar Tabel terbarui presisi tanpa error referensi).

---

## 4. Daftar Screenshot Tersedia (`documentation/screenshots/`)

1. `01_dokumentasi_opendota_api.png` — Dokumentasi resmi `https://docs.opendota.com/` (`GET /heroStats`).
2. `02_proses_pengambilan_data_etl.png` — Log eksekusi live ETL & output JSON.
3. `03_dataset_mentah_heroes_raw.png` — Metadata & sampel JSON `heroes_raw.json`.
4. `04_dataset_cleaning_csv.png` — Audit kualitas data & sampel CSV bersih.
5. `05_struktur_folder_proyek.png` — Pohon struktur direktori lengkap proyek.
6. `06_kode_python_etl.png` — Kode sumber `src/extract.py` & `src/load.py`.
7. `07_database_sqlite_warehouse.png` — Inspeksi `warehouse.db`, FK check, & audit log.
8. `08_struktur_tabel_data_warehouse.png` — Output `PRAGMA table_info` Star Schema.
9. `09_hasil_visualisasi_analisis.png` — Galeri 6 grafik PNG 300 DPI.
10. `10_repository_git_dan_status.png` — Tampilan langsung repositori publik `https://github.com/oktaviano1/opendota-hero-analytics`.
11. `11_workflow_github_actions_yaml.png` — Isi lengkap `.github/workflows/etl.yml`.
12. `12_hasil_pengujian_pytest_dan_idempotensi.png` — Hasil `10/10 pytest` & ringkasan status kelulusan CI.
13. `13_ringkasan_hasil_akhir_proyek.png` — Ringkasan akhir KPI & artefak.
14. `14_github_actions_run_berhasil.png` — Bukti langsung centang hijau GitHub Actions Run #2 (`#46368166385`, `40s`, artefak `1,97 MB`).
*(Ditambah 2 diagram Bab III: `diagram_arsitektur_sistem.png` dan `diagram_star_schema.png`.)*

---

## 5. Satu-Satunya Langkah Akhir Mahasiswa (Pengumpulan ke Dosen)

Sesuai catatan pada lembar soal UTS (*"Jawaban disimpan di Google Drive masing-masing linknya dikirim via LMS, perhatikan batas waktu pengiriman hingga pk 18.00 via SIAKAD"*):

1. Unggah folder `C:\Users\abdil\.gemini\antigravity\scratch\opendota-hero-analytics` (atau minimal `laporan_uts.pdf`, `laporan_uts.docx`, `database/warehouse.db`, `data/`, `outputs/`, dan `FINAL_DELIVERY.md`) ke **Google Drive** Anda.
2. Atur akses berbagi Google Drive menjadi **Anyone with the link can view**.
3. Kirim tautan Google Drive (dan opsional tautan GitHub `https://github.com/oktaviano1/opendota-hero-analytics`) melalui **SIAKAD / LMS** sebelum pukul **18.00 WIB**.

---

## 6. Status Kelengkapan Akhir

- **Identitas Mahasiswa (Abdillah Oktaviandra / NIM 2401010008):** **100% TERISI**.
- **Repositori GitHub & GitHub Actions Cloud Run:** **100% LIVE & SUCCESS**.
- **Laporan DOCX & PDF + Gambar + Tabel + Daftar Pustaka APA 7:** **100% LENGKAP & TERVERIFIKASI**.
