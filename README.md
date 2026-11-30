# Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)

Proyek Ujian Tengah Semester (UTS) Mata Kuliah **Penambangan dan Pengolahan Data** — Semester V, Tahun Akademik 2026–2027, **Politeknik Mardira Indonesia**.

- **Mahasiswa:** Abdillah Oktaviandra (NIM: `2401010008`)
- **Dosen Pengampu:** Raden Deden Ahmad Hidayat, M.Kom.
- **Repositori GitHub:** https://github.com/oktaviano1/opendota-hero-analytics
- **GitHub Actions:** https://github.com/oktaviano1/opendota-hero-analytics/actions

---

## Ringkasan Proyek

Proyek ini mengimplementasikan sistem **Data Warehouse** dan **pipeline ETL otomatis berbasis Python serta GitHub Actions** untuk industri gim daring (*Online Gaming Industry*) dengan objek penelitian **Dota 2**. Seluruh data bersumber dari **OpenDota Public API** (sumber telemetri publik **non-OLTP**).

Keunikan metodologis proyek ini adalah:
> **"Analisis hubungan popularitas dan efektivitas hero serta pembentukan data historis melalui pengumpulan snapshot berkala."**

Sistem memisahkan secara tegas antara **tren harian 7-hari bawaan API** (`FACT_HERO_DAILY_TREND`) dan **data historis snapshot berkala hasil pengumpulan ETL mandiri** (`FACT_HERO_PERFORMANCE`), serta memetakan setiap hero ke dalam **4 Kuadran Meta** (*Meta Dominant*, *Hidden Gem / Specialist*, *Popular Underperformer*, dan *Niche / Out-of-Meta*).

---

## Struktur Folder Proyek

```text
opendota-hero-analytics/
├── .github/workflows/
│   └── etl.yml                        # Workflow otomatisasi GitHub Actions (cron + manual)
├── data/
│   ├── raw/                           # Payload mentah JSON OpenDota + arsip snapshot harian
│   ├── processed/                     # 5 dataset CSV bersih & tervalidasi
│   └── warehouse/
│       └── schema.sql                 # DDL Star Schema SQLite Data Warehouse
├── database/
│   └── warehouse.db                   # Database SQLite Data Warehouse
├── documentation/
│   ├── screenshots/                   # Bukti screenshot autentik proses & hasil
│   ├── ARSITEKTUR.md                  # Dokumentasi arsitektur & Star Schema
│   ├── DATA_DICTIONARY.md             # Kamus data CSV dan tabel Data Warehouse
│   ├── DAFTAR_SCREENSHOT.md           # Indeks keterangan seluruh screenshot
│   ├── PENGUJIAN.md                   # Laporan pengujian & quality control
│   └── PERENCANAAN_PROYEK.md          # Dokumen analisis soal & perencanaan proyek
├── outputs/
│   ├── visualizations/                # 6 grafik PNG resolusi 300 DPI
│   ├── reports/                       # Laporan kualitas data & ringkasan analisis
│   └── logs/                          # Log eksekusi pipeline ETL
├── scripts/
│   ├── run_pipeline.py                # Runner utama dari root proyek
│   ├── generate_report_docx.py        # Generator laporan akademik DOCX
│   └── convert_docx_to_pdf.ps1        # Konverter DOCX ke PDF via Microsoft Word COM
├── src/
│   ├── config.py                      # Konfigurasi path, endpoint, timeout, dan logging
│   ├── extract.py                     # Ekstraksi OpenDota API (rate limit & retry backoff)
│   ├── transform.py                   # Data cleaning, normalisasi, KPI, dan audit kualitas
│   ├── validate.py                    # Validasi skema, domain numerik, dan referensial
│   ├── load.py                        # Loading idempoten Star Schema ke SQLite
│   ├── analysis.py                    # Query analitik OLAP & statistik korelasi/kuadran
│   ├── visualization.py               # Generator 6 visualisasi PNG 300 DPI
│   └── main.py                        # Orkestrator end-to-end pipeline ETL
├── tests/
│   └── test_pipeline.py               # Automated test suite (pytest)
├── requirements.txt
├── laporan_uts.docx
├── laporan_uts.pdf
└── FINAL_DELIVERY.md
```

---

## Cara Menjalankan Proyek dari Awal

### 1. Prasyarat
- Python 3.10 atau lebih baru (diuji pada Python 3.12.8).
- Koneksi internet untuk mengambil data langsung dari `https://api.opendota.com/api`.

### 2. Instalasi Dependensi
```bash
pip install -r requirements.txt
```

### 3. Menjalankan Keseluruhan Pipeline ETL
```bash
python -m src.main
```
Atau menggunakan skrip wrapper:
```bash
python scripts/run_pipeline.py
```
Untuk pengujian ulang secara offline menggunakan raw JSON lokal yang telah tersimpan:
```bash
python -m src.main --cached-raw
```

### 4. Menjalankan Pengujian Otomatis (`pytest`)
```bash
pytest -v tests/test_pipeline.py
```

### 5. Konfigurasi Opsional API Key (Tanpa Hardcoding)
OpenDota API dapat diakses gratis tanpa API key (batas 60 permintaan/menit dan 3.000 permintaan/hari). Jika ingin memakai kunci berbayar, atur variabel lingkungan sebelum menjalankan skrip:
```bash
# PowerShell
$env:OPENDOTA_API_KEY="kunci_anda"
python -m src.main
```

---

## Jadwal Otomatisasi GitHub Actions

File workflow `.github/workflows/etl.yml` dikonfigurasi dengan:
- **Jadwal otomatis (`schedule`):** `0 1 * * *` (setiap hari pukul **01:00 UTC**, setara **08:00 WIB / UTC+7**).
- **Pemicu manual (`workflow_dispatch`):** dapat dijalankan kapan saja melalui tab **Actions** pada repositori GitHub dengan pilihan mode `live_api` atau `cached_raw`.
