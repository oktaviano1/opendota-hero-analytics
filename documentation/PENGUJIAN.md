# LAPORAN PENGUJIAN DAN QUALITY CONTROL
## Proyek: Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)

**Tanggal Pengujian:** 30 November 2026  
**Lingkungan Uji:** Windows 11, Python 3.12.8, SQLite 3, `pytest` 9.2.0

---

## 1. Matriks Kasus Pengujian Sistem

| ID | Nama Pengujian | Tujuan Pengujian | Langkah Pengujian | Hasil Aktual | Status | Bukti Pengujian |
|---|---|---|---|---|---|---|
| TC-01 | Konektivitas & Ekstraksi OpenDota API | Memastikan endpoint publik non-OLTP dapat diakses dengan penanganan *timeout* & *rate limit*. | Menjalankan `python -m src.main` dan memeriksa kode HTTP serta header *rate limit*. | `GET /heroStats` (HTTP 200, 127 hero, `minute=57, day=2986`), `GET /constants/patch` (HTTP 200, 62 patch hingga `7.42`), `GET /metadata` (HTTP 200). Raw JSON tersimpan utuh. | **BERHASIL** | `outputs/logs/etl_pipeline.log`, `data/raw/heroes_raw.json`, Screenshot #02 & #03 |
| TC-02 | Data Cleaning & Audit Kualitas Data | Memastikan nilai kosong, tipe data, normalisasi nama, dan pembagian nol tertangani tanpa penghapusan data sembarangan. | Menjalankan modul `src/transform.py` dan membandingkan metrik sebelum vs sesudah cleaning. | 82 nilai `null` pada `turn_rate` terimputasi median `0,8` (total missing `82 → 0`); 0 duplikasi `hero_id`; 5 dataset CSV terbentuk; keterbatasan `8_pick=0` (127 hero) terdokumentasi. | **BERHASIL** | `outputs/reports/data_quality_report.md`, `data/processed/*.csv`, Screenshot #04 |
| TC-03 | Validasi Data & Deteksi Anomali | Memastikan aturan validasi meloloskan data valid dan menolak data cacat (`win_count > pick_count`). | Menjalankan `src/validate.py` dan unit test `test_validate_catches_invalid_win_gt_pick`. | 18/18 pemeriksaan lulus pada dataset aktual; anomali buatan `win_count > pick_count` berhasil memicu `DataValidationError`. | **BERHASIL** | `pytest` output, Screenshot #12 |
| TC-04 | Pembangunan SQLite Data Warehouse & Relasi FK | Memastikan Star Schema, primary key, foreign key, indeks, dan view terbentuk valid. | Menjalankan `src/load.py`, `PRAGMA foreign_key_check`, dan `test_warehouse_schema_and_foreign_keys`. | 6 tabel terbentuk (`DIM_HERO`: 127, `DIM_TIME`: 1, `DIM_PATCH`: 62, `FACT_HERO_PERFORMANCE`: 127, `FACT_HERO_DAILY_TREND`: 889, `ETL_EXECUTION_LOG`: 3), `0` pelanggaran FK, view mengembalikan 127 baris. | **BERHASIL** | `database/warehouse.db`, `data/warehouse/schema.sql`, Screenshot #07 & #08 |
| TC-05 | Idempotensi & Anti-Duplikasi Re-run ETL | Memastikan eksekusi ulang pipeline pada tanggal yang sama tidak menambah baris ganda pada tabel fakta. | Menjalankan `python -m src.main --cached-raw` dan `test_warehouse_idempotent_reload_no_duplicates`. | Jumlah baris `DIM_HERO` tetap 127, `FACT_HERO_PERFORMANCE` tetap 127, `FACT_HERO_DAILY_TREND` tetap 889; hanya `ETL_EXECUTION_LOG` yang bertambah 1 baris audit. | **BERHASIL** | `outputs/logs/etl_pipeline.log`, Screenshot #02, #07, #12 |
| TC-06 | Perhitungan KPI & Visualisasi PNG 300 DPI | Memastikan seluruh 6 grafik analitik terbentuk tajam, akurat, dan bebas tumpang tindih teks. | Menjalankan `src/analysis.py` dan `src/visualization.py`, lalu memeriksa visual secara langsung. | 6 file PNG 300 DPI terbentuk (`>150 KB`/file), lulus `test_visualizations_exist`, seluruh label & legenda terbaca jelas. | **BERHASIL** | `outputs/visualizations/*.png`, Screenshot #09 |
| TC-07 | Validasi Workflow YAML & Simulasi Lokal | Memastikan sintaks `.github/workflows/etl.yml` valid serta memiliki jadwal `cron` dan `workflow_dispatch`. | Menjalankan `test_github_actions_workflow_yaml_valid` via PyYAML dan menjalankan langkah pipeline secara lokal. | Struktur YAML valid, pemicu `schedule` (`0 1 * * *` UTC = 08:00 WIB) dan `workflow_dispatch` terkonfirmasi; simulasi lokal lulus `exit code 0`. | **BERHASIL** | `.github/workflows/etl.yml`, Screenshot #11 & #12 |
| TC-08 | Eksekusi Cloud GitHub Actions | Memverifikasi eksekusi penuh workflow `.github/workflows/etl.yml` di runner Ubuntu cloud GitHub. | Push repositori ke `https://github.com/oktaviano1/opendota-hero-analytics` lalu memicu `workflow_dispatch` dan memeriksa seluruh langkah & artefak. | Run #2 (`#46368166385`) **Success** dalam `40s` (job `35s`): live ETL, `10/10 pytest`, artefak `opendota-etl-snapshot-2` (`1,97 MB`), dan auto-commit `3719092` oleh `github-actions[bot]`. | **BERHASIL** | `https://github.com/oktaviano1/opendota-hero-analytics/actions/runs/46368166385`, Screenshot #10 & #14 |

---

## 2. Catatan Bug Nyata yang Ditemukan dan Diperbaiki Selama Implementasi

1. **Ketergantungan Opsional `scipy` pada `pandas.Series.corr(method="spearman")`:**
   - *Temuan:* Pada eksekusi perdana `src/analysis.py`, `pandas` memunculkan `ModuleNotFoundError: No module named 'scipy'`.
   - *Perbaikan:* Mengubah perhitungan korelasi peringkat Spearman menjadi korelasi Pearson atas peringkat (`df["pick_rate"].rank().corr(df["win_rate"].rank())`) yang ekuivalen secara matematis tanpa memerlukan dependensi berat `scipy`.
   - *Verifikasi:* Pipeline selesai sukses (`r = 0,3079`, `rho = 0,3523`) dan `pytest` lulus 10/10.
2. **Peringatan Bobot Font Matplotlib (`semibold`) & Tumpang Tindih Label Grafik:**
   - *Temuan:* `DejaVu Sans` mengeluarkan peringatan `Failed to find font weight semibold`, serta label anotasi pada Grafik 1, 3, dan 4 sedikit bertumpuk.
   - *Perbaikan:* Mengganti bobot font menjadi `bold`, memperlebar batas sumbu X Grafik 1, memindahkan label *Pick Rate* ke bagian dasar batang pada Grafik 3, dan menerapkan *offset* anotasi khusus + spasi legenda bawah pada Grafik 4.
   - *Verifikasi:* Regenerasi 6 grafik selesai tanpa peringatan dan lulus inspeksi visual.
3. **Verifikasi Nyata Mekanisme *Retry Exponential Backoff*:**
   - *Temuan:* Saat jaringan hotspot seluler sempat terputus (*connection reset* 10054), modul `src/extract.py` terbukti otomatis melakukan 3 kali percobaan ulang dengan jeda eksponensial (2s → 4s → 8s) dan mencatat error terstruktur di `etl_pipeline.log`. Setelah koneksi pulih, eksekusi berjalan sukses dalam 8,10 detik.
4. **Kegagalan Impor `src` pada GitHub Actions Run #1 (`#46367926387`):**
   - *Temuan:* Saat menjalankan `pytest -v tests/test_pipeline.py` secara langsung di runner Ubuntu GitHub Actions, `pytest` melaporkan `ModuleNotFoundError: No module named 'src'` karena direktori kerja root belum masuk ke `sys.path`.
   - *Perbaikan:* Menambahkan berkas `pytest.ini` (`pythonpath = .`) dan memperbarui workflow menjadi `python -m pytest -v tests/test_pipeline.py` pada commit `2a8bf35`.
   - *Verifikasi:* Eksekusi ulang GitHub Actions Run #2 (`#46368166385`) berhasil penuh (**Success**) di seluruh langkah dalam `40s`.

---

## 3. Daftar Periksa Quality Control Final

- [x] API OpenDota dapat diakses dan terverifikasi (`HTTP 200`, 127 hero, 62 patch).
- [x] Dataset berhasil dikumpulkan secara asli tanpa data fiktif.
- [x] Raw data tersimpan di `data/raw/` dan arsip harian `data/raw/snapshots/`.
- [x] Data cleaning berhasil dengan laporan kualitas sebelum–sesudah (`82 → 0` sel kosong).
- [x] Tidak ada duplikasi kunci pada dataset maupun Data Warehouse.
- [x] Validasi data lulus `18/18` pemeriksaan + `10/10` pengujian `pytest`.
- [x] Database SQLite `database/warehouse.db` berhasil dibuat dari `data/warehouse/schema.sql`.
- [x] Tabel dimensi (`DIM_HERO`, `DIM_TIME`, `DIM_PATCH`) dan tabel fakta (`FACT_HERO_PERFORMANCE`, `FACT_HERO_DAILY_TREND`) berhasil dibuat.
- [x] Relasi *foreign key* terverifikasi (`PRAGMA foreign_key_check` = 0 pelanggaran).
- [x] ETL berjalan tanpa error dan lulus pengujian *idempotent re-run*.
- [x] 6 visualisasi PNG 300 DPI berhasil dibuat dan diverifikasi secara visual.
- [x] Repositori GitHub publik aktif di `https://github.com/oktaviano1/opendota-hero-analytics`.
- [x] Workflow `.github/workflows/etl.yml` lulus validasi YAML.
- [x] Eksekusi cloud GitHub Actions berhasil penuh pada Run #2 (`#46368166385`, `40s`, artefak `1,97 MB`, auto-commit `3719092`).
- [x] 14 screenshot bukti autentik tersimpan di `documentation/screenshots/` beserta `DAFTAR_SCREENSHOT.md`.
- [x] Laporan akademik `laporan_uts.docx` dan `laporan_uts.pdf` atas nama **Abdillah Oktaviandra (NIM 2401010008)** beserta seluruh gambar, tabel, dan daftar pustaka APA 7 tersedia.
- [x] `README.md` dan `FINAL_DELIVERY.md` lengkap dan akurat.
