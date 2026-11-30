# DAFTAR SCREENSHOT BUKTI PENGERJAAN
## Proyek: Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)

Seluruh tangkapan layar (*screenshot*) pada folder `documentation/screenshots/` diambil secara autentik dari dokumentasi resmi OpenDota API melalui browser, hasil eksekusi aktual *pipeline* ETL Python, file dataset mentah dan hasil *cleaning*, basis data SQLite `warehouse.db`, hasil uji otomatis `pytest`, konfigurasi Git/GitHub Actions, serta grafik analitik 300 DPI.

| No | Nama File | Keterangan Singkat | Penjelasan Bukti yang Ditampilkan |
|---:|---|---|---|
| 1 | `01_dokumentasi_opendota_api.png` | Dokumentasi Resmi OpenDota API | Tangkapan layar langsung situs `https://docs.opendota.com/` yang menampilkan daftar endpoint resmi dan spesifikasi `GET /heroStats` beserta contoh respons HTTP 200 JSON. |
| 2 | `02_proses_pengambilan_data_etl.png` | Proses Ekstraksi & Eksekusi Pipeline ETL | Log eksekusi aktual `python -m src.main` pada `2026-11-30` (HTTP 200 `/heroStats`, `/constants/patch`, `/metadata`, header *rate limit* `minute=57, day=2986`, 18/18 validasi lulus, serta ringkasan JSON `last_pipeline_run.json`). |
| 3 | `03_dataset_mentah_heroes_raw.png` | Dataset Mentah (`heroes_raw.json`) | Metadata ekstraksi (`extracted_at_utc`, `snapshot_date`, `record_count=127`), daftar keempat file raw JSON tersimpan, dan sampel struktur JSON asli Hero ID 1 (Anti-Mage). |
| 4 | `04_dataset_cleaning_csv.png` | Dataset Hasil Cleaning (`data/processed/*.csv`) | Ringkasan audit kualitas data sebelum–sesudah *cleaning* (82 sel `turn_rate` `null` → 0 `null`, 0 duplikat), pratinjau `heroes_clean.csv`, dan Top 8 `hero_performance.csv`. |
| 5 | `05_struktur_folder_proyek.png` | Struktur Folder Proyek | Pohon direktori lengkap `opendota-hero-analytics/` beserta ukuran setiap file aktual pada folder `data/`, `src/`, `database/`, `outputs/`, `documentation/`, `.github/`, dan `tests/`. |
| 6 | `06_kode_python_etl.png` | Kode Sumber Python ETL Modular | Cuplikan berbaris kode `src/extract.py` (*rate-limit aware client* dengan *retry exponential backoff*) dan `src/load.py` (*idempotent upsert* ke `FACT_HERO_PERFORMANCE`). |
| 7 | `07_database_sqlite_warehouse.png` | Database SQLite (`warehouse.db`) | Jumlah baris aktual seluruh 6 tabel Data Warehouse, hasil `PRAGMA foreign_key_check` (`0 violations`), log audit `ETL_EXECUTION_LOG`, dan hasil *query live* `VW_HERO_PERFORMANCE_LATEST`. |
| 8 | `08_struktur_tabel_data_warehouse.png` | Struktur Tabel Star Schema | Output aktual `PRAGMA table_info` pada empat tabel inti (`DIM_HERO`, `DIM_TIME`, `DIM_PATCH`, dan `FACT_HERO_PERFORMANCE`) yang menampilkan kolom, tipe data, `notnull`, dan `pk`. |
| 9 | `09_hasil_visualisasi_analisis.png` | Galeri 6 Visualisasi Analitik | Tampilan gabungan keenam grafik PNG resolusi 300 DPI hasil modul `src/visualization.py` yang tersimpan di `outputs/visualizations/`. |
| 10 | `10_repository_git_dan_status.png` | Status Repositori Git Lokal | Output aktual `git branch -vv`, `git status`, dan `git log --stat -n 1` yang membuktikan repositori lokal pada branch `main` telah rapi dan siap diunggah ke GitHub. |
| 11 | `11_workflow_github_actions_yaml.png` | File Workflow GitHub Actions | Isi lengkap `.github/workflows/etl.yml` termasuk pemicu `schedule` (`cron: '0 1 * * *'` = 08:00 WIB), `workflow_dispatch`, eksekusi ETL, `pytest`, unggah artefak, dan penanganan kegagalan. |
| 12 | `12_hasil_pengujian_pytest_dan_idempotensi.png` | Pengujian Otomatis (`pytest`) & Status Actions | Output aktual `pytest -v tests/test_pipeline.py` (`10 passed`) serta tabel transparan status validasi YAML, simulasi lokal, dan status tunggu *push* cloud GitHub Actions. |
| 13 | `13_ringkasan_hasil_akhir_proyek.png` | Ringkasan Hasil Akhir Proyek | Dasbor ringkas hasil aktual proyek (127 hero, Patch 7.42, 35.079.642 pick, Pearson `r = 0,3079`, distribusi 4 kuadran meta, dan kelengkapan artefak). |
