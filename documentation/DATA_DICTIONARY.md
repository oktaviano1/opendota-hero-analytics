# DATA DICTIONARY
## Proyek: Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)

Dokumen ini mendeskripsikan seluruh dataset CSV hasil pembersihan (*processed datasets*) serta seluruh tabel dimensi, tabel fakta, dan tabel audit pada SQLite Data Warehouse (`database/warehouse.db`).

---

## BAGIAN A — DATASET CSV HASIL CLEANING & TRANSFORMASI (`data/processed/`)

### 1. `heroes_clean.csv`
Berisi katalog master hero Dota 2 hasil pembersihan dan normalisasi dari endpoint `GET /api/heroStats`.

| Nama Kolom | Tipe Data | Deskripsi | Sumber / Transformasi |
|---|---|---|---|
| `hero_id` | Integer | Identifier unik hero dari Dota 2 / OpenDota | `id` (unik, non-null) |
| `hero_internal_name` | String | Nama internal engine Dota 2 (mis. `npc_dota_hero_antimage`) | `name` |
| `hero_name` | String | Nama tampilan hero yang dinormalisasi | `localized_name` (dibersihkan dari spasi berlebih) |
| `primary_attr_code` | String | Kode atribut primer (`str`, `agi`, `int`, `all`) | `primary_attr` |
| `primary_attribute` | String | Label lengkap atribut primer (`Strength`, `Agility`, `Intelligence`, `Universal`) | Pemetaan kode `primary_attr` |
| `attack_type` | String | Jenis serangan (`Melee` atau `Ranged`) | `attack_type` |
| `primary_role` | String | Peran utama hero (elemen pertama dari daftar `roles`) | `roles[0]` |
| `roles` | String | Seluruh peran hero dipisahkan pemisah `\|` | `" \| ".join(roles)` |
| `role_count` | Integer | Jumlah peran yang dimiliki hero | `len(roles)` |
| `base_health` | Float | Poin kesehatan dasar hero | `base_health` |
| `base_mana` | Float | Poin mana dasar hero | `base_mana` |
| `base_armor` | Float | Nilai armor dasar hero | `base_armor` |
| `move_speed` | Integer | Kecepatan gerak dasar hero | `move_speed` |
| `turn_rate` | Float | Laju putar hero (nilai `null` diimputasi dengan median non-null) | `turn_rate` (terimputasi) |
| `cm_enabled` | Integer | Status aktif di Captain's Mode (`1` = aktif, `0` = tidak) | `cm_enabled` |

### 2. `hero_performance.csv`
Berisi metrik kinerja publik, profesional, turbo, serta KPI turunan per hero pada tanggal snapshot terbaru.

| Nama Kolom | Tipe Data | Deskripsi | Rumus / Catatan |
|---|---|---|---|
| `snapshot_date` | String (Date) | Tanggal pengambilan snapshot (UTC, `YYYY-MM-DD`) | Waktu eksekusi ETL |
| `patch_id` | Integer | ID numerik patch aktif dari `/api/constants/patch` | Patch terbaru berdasarkan tanggal |
| `patch_version` | String | Nomor versi patch aktif (mis. `7.42`) | `name` dari `/constants/patch` |
| `hero_id` | Integer | Identifier unik hero | Kunci penghubung ke `heroes_clean.csv` |
| `hero_name` | String | Nama hero ternormalisasi | Dari `heroes_clean` |
| `primary_attribute` | String | Atribut primer hero | `Strength`/`Agility`/`Intelligence`/`Universal` |
| `attack_type` | String | Tipe serangan hero | `Melee`/`Ranged` |
| `primary_role` | String | Peran utama hero | Elemen pertama `roles` |
| `pick_count` | Integer | Total pemilihan publik pada jendela bergulir API (`pub_pick`) | Non-negatif |
| `win_count` | Integer | Total kemenangan publik (`pub_win`) | `0 <= win_count <= pick_count` |
| `loss_count` | Integer | Total kekalahan publik | `pick_count - win_count` |
| `win_rate` | Float | Persentase kemenangan publik (%) | `(win_count / pick_count) * 100` (aman bagi nol) |
| `pick_rate` | Float | Persentase probabilitas pemilihan per pertandingan 5v5 (%) | `(pick_count / (SUM(pick_count) / 10)) * 100` |
| `pro_pick_count` | Integer | Jumlah pemilihan di pertandingan profesional | `pro_pick` |
| `pro_win_count` | Integer | Jumlah kemenangan di pertandingan profesional | `pro_win` |
| `pro_ban_count` | Integer | Jumlah larangan (*ban*) di pertandingan profesional | `pro_ban` |
| `pro_win_rate` | Float (Nullable) | Persentase kemenangan profesional (`NaN` jika `pro_pick == 0`) | `(pro_win / pro_pick) * 100` |
| `turbo_pick_count` | Integer | Jumlah pemilihan pada mode Turbo | `turbo_picks` |
| `turbo_win_count` | Integer | Jumlah kemenangan pada mode Turbo | `turbo_wins` |
| `turbo_win_rate` | Float | Persentase kemenangan mode Turbo (%) | `(turbo_win / turbo_pick) * 100` |
| `effectiveness_score` | Float | Skor dampak efektivitas tertimbang volume pick | `(win_rate - 50) * log10(pick_count + 1)` |
| `meta_quadrant` | String | Klasifikasi 4 kuadran popularitas vs efektivitas | Basis median `pick_rate` & ambang WR 50% |
| `extracted_at_utc` | String (ISO-8601) | Stem waktu presisi ekstraksi API dalam UTC | `YYYY-MM-DDTHH:MM:SSZ` |

### 3. `hero_snapshot.csv`
Berisi riwayat akumulasi snapshot berkala hasil pengumpulan ETL mandiri. Bersifat inkremental dan idempoten berdasarkan kunci komposit `(snapshot_date, hero_id)`.

| Nama Kolom | Tipe Data | Deskripsi |
|---|---|---|
| `snapshot_date` | String (Date) | Tanggal snapshot UTC (`YYYY-MM-DD`) |
| `extracted_at_utc` | String | Stem waktu presisi eksekusi ETL (UTC) |
| `patch_version` | String | Versi patch aktif saat snapshot diambil |
| `hero_id` | Integer | Identifier unik hero |
| `hero_name` | String | Nama hero ternormalisasi |
| `pick_count` | Integer | Total pick publik pada snapshot tersebut |
| `win_count` | Integer | Total win publik pada snapshot tersebut |
| `loss_count` | Integer | Total loss publik pada snapshot tersebut |
| `win_rate` | Float | Win rate (%) pada snapshot tersebut |
| `pick_rate` | Float | Pick rate (%) pada snapshot tersebut |
| `effectiveness_score` | Float | Skor dampak efektivitas hero |
| `meta_quadrant` | String | Klasifikasi kuadran meta hero |

### 4. `patch_reference.csv`
Berisi daftar versi patch resmi Dota 2 yang diverifikasi dari `GET /api/constants/patch`.

| Nama Kolom | Tipe Data | Deskripsi |
|---|---|---|
| `patch_id` | Integer | ID unik patch dari OpenDota |
| `patch_version` | String | Nama/versi patch resmi (mis. `6.70` s.d. `7.42`) |
| `patch_date` | String (Date) | Tanggal rilis patch (`YYYY-MM-DD`) |
| `patch_timestamp_utc` | String | Stem waktu rilis patch lengkap dalam UTC |

### 5. `hero_daily_trend.csv`
Berisi tren harian jangka pendek (7 hari bergulir) yang berasal langsung dari array `pub_pick_trend` dan `pub_win_trend` pada OpenDota API. Dipisahkan secara tegas dari `hero_snapshot.csv`.

| Nama Kolom | Tipe Data | Deskripsi |
|---|---|---|
| `snapshot_date` | String (Date) | Tanggal ekstraksi API |
| `patch_version` | String | Versi patch aktif |
| `hero_id` | Integer | Identifier unik hero |
| `hero_name` | String | Nama hero |
| `day_offset` | Integer | Selisih hari terhadap tanggal ekstraksi (`-6` s.d. `0`) |
| `trend_date` | String (Date) | Tanggal kalender observasi harian |
| `daily_pick_count` | Integer | Jumlah pick pada hari tersebut |
| `daily_win_count` | Integer | Jumlah win pada hari tersebut |
| `daily_win_rate` | Float | Persentase kemenangan harian (%) |
| `is_partial_day` | Integer | Penanda hari berjalan belum penuh (`1` untuk `day_offset = 0`, `0` untuk hari penuh) |

---

## BAGIAN B — TABEL DATA WAREHOUSE SQLITE (`database/warehouse.db`)

### 1. `DIM_HERO`
- **Primary Key:** `hero_key` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
- **Natural Key:** `hero_id` (`INTEGER NOT NULL UNIQUE`)
- **Kolom:** `hero_key`, `hero_id`, `hero_internal_name`, `hero_name`, `primary_attr_code`, `primary_attribute`, `attack_type`, `roles`, `primary_role`, `role_count`, `base_health`, `base_mana`, `base_armor`, `move_speed`, `cm_enabled`.

### 2. `DIM_TIME`
- **Primary Key:** `time_key` (`INTEGER PRIMARY KEY`, format `YYYYMMDD`)
- **Natural Key:** `snapshot_date` (`TEXT NOT NULL UNIQUE`)
- **Kolom:** `time_key`, `snapshot_date`, `day`, `month`, `year`, `day_of_week`, `quarter`.

### 3. `DIM_PATCH`
- **Primary Key:** `patch_key` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
- **Natural Keys:** `patch_id` (`UNIQUE`), `patch_version` (`UNIQUE`)
- **Kolom:** `patch_key`, `patch_id`, `patch_version`, `patch_date`.

### 4. `FACT_HERO_PERFORMANCE`
- **Primary Key:** `performance_key` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
- **Foreign Keys:** `hero_key -> DIM_HERO(hero_key)`, `time_key -> DIM_TIME(time_key)`, `patch_key -> DIM_PATCH(patch_key)`
- **Unique Grain Constraint:** `UNIQUE(hero_key, time_key, patch_key)`
- **Measures:** `pick_count`, `win_count`, `loss_count`, `win_rate`, `pick_rate`, `pro_pick_count`, `pro_win_count`, `pro_ban_count`, `pro_win_rate`, `turbo_pick_count`, `turbo_win_count`, `effectiveness_score`, `meta_quadrant`, `extracted_at_utc`.

### 5. `FACT_HERO_DAILY_TREND`
- **Primary Key:** `trend_key` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
- **Foreign Keys:** `hero_key -> DIM_HERO(hero_key)`, `snapshot_time_key -> DIM_TIME(time_key)`, `patch_key -> DIM_PATCH(patch_key)`
- **Unique Grain Constraint:** `UNIQUE(hero_key, snapshot_time_key, day_offset)`
- **Measures:** `day_offset`, `trend_date`, `daily_pick_count`, `daily_win_count`, `daily_win_rate`, `is_partial_day`.

### 6. `ETL_EXECUTION_LOG`
- **Primary Key:** `run_id` (`INTEGER PRIMARY KEY AUTOINCREMENT`)
- **Kolom:** `run_timestamp_utc`, `snapshot_date`, `active_patch`, `heroes_extracted`, `heroes_loaded`, `trend_rows_loaded`, `status`, `notes`.

### 7. View Analitik: `VW_HERO_PERFORMANCE_LATEST`
Menggabungkan `FACT_HERO_PERFORMANCE` dengan `DIM_HERO`, `DIM_TIME`, dan `DIM_PATCH` khusus untuk tanggal snapshot terbaru (`MAX(time_key)`), memudahkan *query* pelaporan dan pembuatan grafik.
