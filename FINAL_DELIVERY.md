# FINAL DELIVERY — PROYEK UTS PENAMBANGAN DAN PENGOLAHAN DATA

**Judul Proyek:** Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)  
**Institusi:** Politeknik Mardira Indonesia — Semester V, Tahun Akademik 2026–2027  
**Dosen Pengampu:** Raden Deden Ahmad Hidayat, M.Kom.  
**Lokasi Folder Utama Proyek:** `C:\Users\abdil\.gemini\antigravity\scratch\opendota-hero-analytics`  
**Tanggal Penyelesaian & Verifikasi:** 30 November 2026

---

## 1. Ringkasan Pekerjaan

Seluruh proyek Ujian Tengah Semester (UTS) telah dibangun dari kondisi kosong (0%) hingga siap diperiksa dan dikumpulkan, mencakup:

1. **Industri & Proses Bisnis Spesifik (Non-Perkuliahan):** Industri Gim Daring (*Online Gaming Industry*, objek **Dota 2**) dengan proses bisnis *Game Balance & Metagame Analytics*.
2. **Sumber Data Non-OLTP Asli:** Ekstraksi langsung dari **OpenDota Public API** (`/api/heroStats`, `/api/constants/patch`, `/api/metadata`) menghasilkan **127 hero**, **62 versi patch** (terbaru **Patch 7.42**, rilis `2026-11-18`), dan **35.079.642** pemilihan publik (~**3.507.964** estimasi pertandingan 5v5).
3. **Data Cleaning & Kualitas Data Nyata:** Audit sebelum–sesudah *cleaning* mendeteksi dan menangani **82 nilai `null` pada `turn_rate`** (imputasi median `0,8` tanpa menghapus baris hero), `0` duplikasi `hero_id`, validasi `18/18` aturan integritas, serta dokumentasi keterbatasan `8_pick = 0` pada bracket Immortal.
4. **Data Warehouse Star Schema (SQLite):** `database/warehouse.db` dibangun dari `data/warehouse/schema.sql` (`PRAGMA foreign_keys = ON`) dengan tabel `DIM_HERO` (127), `DIM_TIME` (1), `DIM_PATCH` (62), `FACT_HERO_PERFORMANCE` (127), `FACT_HERO_DAILY_TREND` (889), `ETL_EXECUTION_LOG` (3), dan view `VW_HERO_PERFORMANCE_LATEST`, terverifikasi `0` pelanggaran *foreign key* dan lulus uji re-run idempoten anti-duplikasi.
5. **Keunikan Analitik & Visualisasi:** Pemetaan **4 Kuadran Popularitas vs Efektivitas** (*Meta Dominant*: 35, *Hidden Gem*: 18, *Popular Underperformer*: 29, *Niche*: 45; korelasi lemah Pearson `r = 0,3079`, Spearman `ρ = 0,3523`) serta pemisahan tegas antara tren 6-hari penuh bawaan API dan akumulasi snapshot berkala mandiri, divisualisasikan dalam **6 grafik PNG 300 DPI**.
6. **Otomatisasi Python & GitHub Actions:** Pipeline ETL modular (`src/`), *automated test suite* (`10/10 pytest` lulus), repositori Git lokal siap *push* pada branch `main`, serta workflow `.github/workflows/etl.yml` terjadwal harian `01:00 UTC` (`08:00 WIB`) + `workflow_dispatch` yang telah lulus validasi YAML.
7. **Dokumentasi, Screenshot Autentik & Laporan Akademik Lengkap:** 13 tangkapan layar bukti pengerjaan + 2 diagram arsitektur/Star Schema, dokumentasi teknis lengkap, serta **laporan akademik 52 halaman** dalam format **DOCX** (`laporan_uts.docx`) dan **PDF** (`laporan_uts.pdf`) dengan Daftar Isi, Daftar Gambar, dan Daftar Tabel terbarui otomatis melalui Microsoft Word.

---

## 2. Daftar Lengkap File yang Dihasilkan dan Lokasinya

| Kategori | File | Lokasi Relatif | Status |
|---|---|---|---|
| **Laporan Akademik (DOCX)** | `laporan_uts.docx` (3.995 KB, 52 hal.) | `laporan_uts.docx` | Selesai & Terverifikasi |
| **Laporan Akademik (PDF)** | `laporan_uts.pdf` (2.156 KB, 52 hal.) | `laporan_uts.pdf` | Selesai & Terverifikasi |
| **Ringkasan Pengumpulan** | `FINAL_DELIVERY.md` | `FINAL_DELIVERY.md` | Selesai |
| **Dokumentasi Utama** | `README.md`, `requirements.txt`, `.gitignore` | Root proyek | Selesai |
| **Source Code ETL Python** | `config.py`, `extract.py`, `transform.py`, `validate.py`, `load.py`, `analysis.py`, `visualization.py`, `main.py` | `src/` | Selesai & Teruji |
| **Skrip Pendukung** | `run_pipeline.py`, `capture_evidence_screenshots.py`, `generate_diagrams.py`, `generate_report_docx.py`, `convert_docx_to_pdf.ps1` | `scripts/` | Selesai & Teruji |
| **Pengujian Otomatis** | `test_pipeline.py` (10 test cases) | `tests/test_pipeline.py` | 10/10 Lulus |
| **Dataset Mentah (Raw JSON)** | `heroes_raw.json`, `patches_raw.json`, `api_metadata_raw.json`, `snapshots/heroes_raw_20261130.json` | `data/raw/` | Selesai (Live API) |
| **Dataset Hasil Cleaning (CSV)** | `heroes_clean.csv`, `hero_performance.csv`, `hero_snapshot.csv`, `patch_reference.csv`, `hero_daily_trend.csv` | `data/processed/` | Selesai (5 CSV) |
| **SQL Schema & Database** | `schema.sql`, `warehouse.db` | `data/warehouse/schema.sql`, `database/warehouse.db` | Selesai & FK Valid |
| **Visualisasi PNG (300 DPI)** | `01_top10_pick_count.png` s.d. `06_performance_by_attribute_and_role.png` | `outputs/visualizations/` | 6/6 Terverifikasi Visual |
| **Laporan Kualitas & Analisis** | `data_quality_report.{json,md}`, `analysis_summary.{json,md}`, `last_pipeline_run.json`, `etl_pipeline.log` | `outputs/reports/`, `outputs/logs/` | Selesai |
| **Workflow GitHub Actions** | `etl.yml` (cron `0 1 * * *` UTC = 08:00 WIB + `workflow_dispatch`) | `.github/workflows/etl.yml` | YAML Tervalidasi |
| **Dokumentasi Teknis** | `PERENCANAAN_PROYEK.md`, `ARSITEKTUR.md`, `DATA_DICTIONARY.md`, `PENGUJIAN.md`, `DAFTAR_SCREENSHOT.md` | `documentation/` | Selesai |
| **Screenshot & Diagram** | 13 screenshot bukti + 2 diagram arsitektur & Star Schema | `documentation/screenshots/` | 15 PNG Terverifikasi |

---

## 3. Ringkasan Hasil Pengujian

- **Eksekusi Live ETL (`python -m src.main`):** **BERHASIL** (`exit code 0`, durasi `8,10 detik`, `HTTP 200` untuk 3 endpoint, `18/18` validasi lulus).
- **Eksekusi Ulang Idempoten (`python -m src.main --cached-raw`):** **BERHASIL** (`exit code 0`, durasi `4,01 detik`, `FACT_HERO_PERFORMANCE` tetap 127 baris, `0` duplikasi).
- **Pengujian Otomatis (`pytest -v tests/test_pipeline.py`):** **BERHASIL** (`10 passed in 1.44s`).
- **Integritas Foreign Key SQLite (`PRAGMA foreign_key_check`):** **BERHASIL** (`0 violations`).
- **Validasi Workflow YAML:** **BERHASIL** (lulus PyYAML & `test_github_actions_workflow_yaml_valid`).
- **Ekspor Laporan Word → PDF:** **BERHASIL** (52 halaman, TOC/Daftar Gambar/Daftar Tabel terbarui presisi tanpa error referensi).

---

## 4. Status GitHub Repository dan GitHub Actions

- **Status Git Lokal:** Repositori Git telah diinisialisasi pada cabang `main` dengan seluruh artefak ter-commit rapi.
- **Status Remote GitHub & Cloud Actions:** **Belum di-push ke remote GitHub** karena `gh` CLI tidak terpasang dan sesuai aturan keamanan/privasi, pembuatan repositori baru (*Public* vs *Private*) serta *push* dilakukan oleh pemilik akun. Tidak ada klaim palsu mengenai keberhasilan eksekusi runner cloud GitHub Actions sebelum Anda mengunggah repositori dan menjalankannya.

---

## 5. Daftar Screenshot Tersedia (`documentation/screenshots/`)

1. `01_dokumentasi_opendota_api.png` — Dokumentasi resmi `https://docs.opendota.com/` (`GET /heroStats`).
2. `02_proses_pengambilan_data_etl.png` — Log eksekusi live ETL & output JSON.
3. `03_dataset_mentah_heroes_raw.png` — Metadata & sampel JSON `heroes_raw.json`.
4. `04_dataset_cleaning_csv.png` — Audit kualitas data & sampel CSV bersih.
5. `05_struktur_folder_proyek.png` — Pohon struktur direktori lengkap proyek.
6. `06_kode_python_etl.png` — Kode sumber `src/extract.py` & `src/load.py`.
7. `07_database_sqlite_warehouse.png` — Inspeksi `warehouse.db`, FK check, & audit log.
8. `08_struktur_tabel_data_warehouse.png` — Output `PRAGMA table_info` Star Schema.
9. `09_hasil_visualisasi_analisis.png` — Galeri 6 grafik PNG 300 DPI.
10. `10_repository_git_dan_status.png` — Status repositori Git lokal siap *push*.
11. `11_workflow_github_actions_yaml.png` — Isi lengkap `.github/workflows/etl.yml`.
12. `12_hasil_pengujian_pytest_dan_idempotensi.png` — Hasil `10/10 pytest` & status Actions.
13. `13_ringkasan_hasil_akhir_proyek.png` — Ringkasan akhir KPI & artefak.
*(Ditambah 2 diagram Bab III: `diagram_arsitektur_sistem.png` dan `diagram_star_schema.png`.)*

---

## 6. Hal-Hal yang Masih Membutuhkan Tindakan Manual Mahasiswa (Sangat Minimal)

1. **Mengisi Nama Lengkap & NIM pada Laporan:** Buka `laporan_uts.docx`, ganti placeholder `[Nama Lengkap Mahasiswa]` dan `[Isi NIM Mahasiswa]` pada Halaman Sampul & Halaman Identitas (serta link GitHub di Lampiran F setelah push), lalu klik *Save as PDF* (atau jalankan ulang `powershell -ExecutionPolicy Bypass -File scripts/convert_docx_to_pdf.ps1`).
2. **Push ke GitHub & Jalankan GitHub Actions:**
   - Buat repositori baru bernama `opendota-hero-analytics` di akun GitHub Anda (pilih **Public** atau **Private** sesuai kebutuhan pengumpulan ke dosen).
   - Jalankan dari folder proyek:
     ```bash
     git remote add origin https://github.com/<username-github-anda>/opendota-hero-analytics.git
     git push -u origin main
     ```
   - Buka tab **Actions** di GitHub → pilih **OpenDota Hero Analytics ETL Pipeline** → klik **Run workflow** untuk menguji langsung runner cloud GitHub Actions.
3. **Unggah ke Google Drive & Kirim Link via SIAKAD/LMS:** Sesuai catatan pada lembar soal UTS (*"Jawaban disimpan di Google Drive masing-masing linknya dikirim via LMS, perhatikan batas waktu pengiriman hingga pk 18.00 via SIAKAD"*), unggah folder `opendota-hero-analytics` (atau paket berisi `laporan_uts.docx`, `laporan_uts.pdf`, source code, dataset, database, dan link GitHub) ke Google Drive Anda, atur izin akses (*Anyone with the link can view*), lalu kirim tautannya melalui SIAKAD/LMS sebelum pukul 18.00 WIB.

---

## 7. Status Kelengkapan Laporan

- **Kelengkapan Struktur (Bagian Awal, BAB I–VI, Daftar Pustaka APA 7, Lampiran):** **100% LENGKAP**.
- **Kepatuhan Format Akademik (A4, Times New Roman, Margin 4-4-3-3, Spasi 1,5, Indent 1,25 cm, Penomoran Romawi + Arab, TOC/LOF/LOT Otomatis):** **100% TERVERIFIKASI** (dengan catatan asumsi format konvensional tercantum jelas).
- **Kelengkapan Implementasi Teknis & Pengujian Lokal:** **100% LENGKAP & LULUS UJI**.
