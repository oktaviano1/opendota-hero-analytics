# ARSITEKTUR SISTEM & DATA WAREHOUSE
## Proyek: Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)

## 1. Gambaran Umum Arsitektur End-to-End

Sistem dibangun mengikuti pola arsitektur *batch-automated analytical data pipeline* yang memisahkan lapisan ekstraksi mentah (*staging/raw*), lapisan transformasi dan validasi (*processed*), lapisan penyimpanan dimensional (*Data Warehouse* SQLite), serta lapisan konsumsi analitik dan visualisasi.

```mermaid
flowchart LR
    A["OpenDota Public API\n(/heroStats & /constants/patch)"] --> B["Extract Module\n(src/extract.py)"]
    B --> C["Raw JSON Storage\n(data/raw/)"]
    C --> D["Transform & Cleaning\n(src/transform.py)"]
    D --> E["Data Validation\n(src/validate.py)"]
    E --> F["Processed CSV Datasets\n(data/processed/)"]
    F --> G["Warehouse Loader\n(src/load.py)"]
    G --> H[("SQLite Data Warehouse\ndatabase/warehouse.db\nStar Schema")]
    H --> I["Analytical Engine\n(src/analysis.py)"]
    I --> J["Visualizations & Reports\n(outputs/)"]
    K["GitHub Actions\n(.github/workflows/etl.yml)\nCron + workflow_dispatch"] -. Orkestrasi Otomatis .-> B
```

## 2. Alasan Penggunaan Sumber Data Non-OLTP

OpenDota Public API memenuhi kriteria sumber data **non-OLTP** karena:
- Data yang diambil bukan berasal dari tabel transaksional operasional (seperti pencatatan kasir, *order entry*, atau transaksi CRUD internal).
- Endpoint `/api/heroStats` menyajikan data **telemetri agregat publik** (*analytical telemetry*) yang telah diparsing dari *replay* pertandingan Dota 2 di ekosistem global, sementara `/api/constants/patch` menyediakan data referensi metadata statis dari repositori `dotaconstants`.
- Pipeline melakukan pengumpulan *read-only* melalui protokol HTTP/JSON dengan mematuhi *rate limit* resmi OpenDota (60 permintaan/menit dan 3.000 permintaan/hari pada tingkat gratis, diverifikasi langsung melalui endpoint `/api/metadata` serta header `X-Rate-Limit-Remaining-Minute` dan `X-Rate-Limit-Remaining-Day`).

## 3. Pemodelan Dimensional (Star Schema)

Data Warehouse menggunakan pendekatan *Star Schema* pada SQLite 3 (`database/warehouse.db`) dengan `PRAGMA foreign_keys = ON`.

```mermaid
erDiagram
    DIM_HERO {
        INTEGER hero_key PK
        INTEGER hero_id UK
        TEXT hero_internal_name
        TEXT hero_name
        TEXT primary_attr_code
        TEXT primary_attribute
        TEXT attack_type
        TEXT roles
        TEXT primary_role
        INTEGER role_count
        REAL base_health
        REAL base_mana
        REAL base_armor
        INTEGER move_speed
        INTEGER cm_enabled
    }

    DIM_TIME {
        INTEGER time_key PK
        TEXT snapshot_date UK
        INTEGER day
        INTEGER month
        INTEGER year
        TEXT day_of_week
        INTEGER quarter
    }

    DIM_PATCH {
        INTEGER patch_key PK
        INTEGER patch_id UK
        TEXT patch_version UK
        TEXT patch_date
    }

    FACT_HERO_PERFORMANCE {
        INTEGER performance_key PK
        INTEGER hero_key FK
        INTEGER time_key FK
        INTEGER patch_key FK
        INTEGER pick_count
        INTEGER win_count
        INTEGER loss_count
        REAL win_rate
        REAL pick_rate
        INTEGER pro_pick_count
        INTEGER pro_win_count
        INTEGER pro_ban_count
        REAL pro_win_rate
        INTEGER turbo_pick_count
        INTEGER turbo_win_count
        REAL effectiveness_score
        TEXT meta_quadrant
        TEXT extracted_at_utc
    }

    FACT_HERO_DAILY_TREND {
        INTEGER trend_key PK
        INTEGER hero_key FK
        INTEGER snapshot_time_key FK
        INTEGER patch_key FK
        INTEGER day_offset
        TEXT trend_date
        INTEGER daily_pick_count
        INTEGER daily_win_count
        REAL daily_win_rate
        INTEGER is_partial_day
    }

    DIM_HERO ||--o{ FACT_HERO_PERFORMANCE : "hero_key"
    DIM_TIME ||--o{ FACT_HERO_PERFORMANCE : "time_key"
    DIM_PATCH ||--o{ FACT_HERO_PERFORMANCE : "patch_key"
    DIM_HERO ||--o{ FACT_HERO_DAILY_TREND : "hero_key"
    DIM_TIME ||--o{ FACT_HERO_DAILY_TREND : "snapshot_time_key"
    DIM_PATCH ||--o{ FACT_HERO_DAILY_TREND : "patch_key"
```

## 4. Pemisahan Tegas Data Historis API vs Snapshot Koleksi Sendiri

Agar integritas metodologis tetap terjaga, arsitektur memisahkan secara eksplisit dua jenis data temporal:

1. **Data Historis Snapshot Berkala (`FACT_HERO_PERFORMANCE` & `hero_snapshot.csv`):**
   - Dibentuk secara bertahap oleh *pipeline* ETL dan otomatisasi GitHub Actions setiap hari.
   - Setiap eksekusi pada tanggal baru (`time_key`) menambahkan satu *snapshot* baru per hero yang terikat pada versi patch aktif (`patch_key`).
   - Dilindungi oleh *constraint* `UNIQUE(hero_key, time_key, patch_key)` sehingga eksekusi ulang pada hari yang sama bersifat **idempoten** (memperbarui nilai terbaru tanpa menciptakan duplikasi baris).
2. **Data Tren Harian Jangka Pendek Bawaan API (`FACT_HERO_DAILY_TREND` & `hero_daily_trend.csv`):**
   - Berasal langsung dari array `pub_pick_trend` dan `pub_win_trend` (7 elemen harian bergulir) yang disediakan oleh endpoint `/api/heroStats`.
   - Elemen terakhir (`day_offset = 0`) ditandai `is_partial_day = 1` karena hari berjalan UTC belum selesai sepenuhnya saat ekstraksi.
   - Tidak pernah diklaim sebagai data historis lintas-patch jangka panjang.

## 5. Rancangan Otomatisasi GitHub Actions

- **File Workflow:** `.github/workflows/etl.yml`
- **Pemicu (*Triggers*):**
  - `schedule`: `cron: '0 1 * * *'` — berjalan setiap hari pukul **01:00 UTC**, yang setara dengan **08:00 WIB (UTC+7)**. Pemilihan pukul 01:00 UTC memastikan data harian UTC sebelumnya telah teragregasi stabil di server OpenDota sekaligus memudahkan pemantauan pagi hari di Indonesia.
  - `workflow_dispatch`: Memungkinkan eksekusi manual kapan saja untuk pengujian atau pembaruan ad-hoc.
- **Keamanan & Kredensial:** Tidak ada *API key* atau kredensial yang ditulis secara *hardcoded*. Jika pengguna di masa depan ingin menggunakan *OpenDota API key* berbayar, konfigurasi mendukung variabel lingkungan opsional `OPENDOTA_API_KEY` melalui *GitHub Secrets*.
