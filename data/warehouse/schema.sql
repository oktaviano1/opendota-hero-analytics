-- ============================================================================
-- DATA WAREHOUSE SCHEMA: OPENDOTA HERO ANALYTICS
-- Pendekatan : Dimensional Modeling (Star Schema)
-- DBMS       : SQLite 3 (PRAGMA foreign_keys = ON)
-- Sumber Data: OpenDota Public API (Non-OLTP REST API Telemetry)
-- ============================================================================

PRAGMA foreign_keys = ON;

-- ----------------------------------------------------------------------------
-- 1. DIM_HERO: Dimensi master entitas hero Dota 2
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS DIM_HERO (
    hero_key            INTEGER PRIMARY KEY AUTOINCREMENT,
    hero_id             INTEGER NOT NULL UNIQUE,
    hero_internal_name  TEXT    NOT NULL,
    hero_name           TEXT    NOT NULL,
    primary_attr_code   TEXT    NOT NULL CHECK (primary_attr_code IN ('str', 'agi', 'int', 'all')),
    primary_attribute   TEXT    NOT NULL CHECK (primary_attribute IN ('Strength', 'Agility', 'Intelligence', 'Universal')),
    attack_type         TEXT    NOT NULL CHECK (attack_type IN ('Melee', 'Ranged')),
    roles               TEXT    NOT NULL,
    primary_role        TEXT    NOT NULL,
    role_count          INTEGER NOT NULL CHECK (role_count >= 1),
    base_health         REAL,
    base_mana           REAL,
    base_armor          REAL,
    move_speed          INTEGER,
    cm_enabled          INTEGER NOT NULL DEFAULT 1 CHECK (cm_enabled IN (0, 1))
);

-- ----------------------------------------------------------------------------
-- 2. DIM_TIME: Dimensi kalender waktu pengambilan snapshot
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS DIM_TIME (
    time_key            INTEGER PRIMARY KEY,         -- Format YYYYMMDD (mis. 20261130)
    snapshot_date       TEXT    NOT NULL UNIQUE,     -- ISO 8601: YYYY-MM-DD
    day                 INTEGER NOT NULL CHECK (day BETWEEN 1 AND 31),
    month               INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    year                INTEGER NOT NULL CHECK (year >= 2010),
    day_of_week         TEXT    NOT NULL,
    quarter             INTEGER NOT NULL CHECK (quarter BETWEEN 1 AND 4)
);

-- ----------------------------------------------------------------------------
-- 3. DIM_PATCH: Dimensi versi patch resmi Dota 2 dari /api/constants/patch
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS DIM_PATCH (
    patch_key           INTEGER PRIMARY KEY AUTOINCREMENT,
    patch_id            INTEGER NOT NULL UNIQUE,
    patch_version       TEXT    NOT NULL UNIQUE,
    patch_date          TEXT    NOT NULL             -- ISO 8601: YYYY-MM-DD
);

-- ----------------------------------------------------------------------------
-- 4. FACT_HERO_PERFORMANCE: Tabel fakta performa hero per snapshot & patch
--    Grain: 1 baris = 1 hero pada 1 tanggal snapshot & 1 versi patch aktif
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS FACT_HERO_PERFORMANCE (
    performance_key     INTEGER PRIMARY KEY AUTOINCREMENT,
    hero_key            INTEGER NOT NULL,
    time_key            INTEGER NOT NULL,
    patch_key           INTEGER NOT NULL,
    pick_count          INTEGER NOT NULL CHECK (pick_count >= 0),
    win_count           INTEGER NOT NULL CHECK (win_count >= 0),
    loss_count          INTEGER NOT NULL CHECK (loss_count >= 0),
    win_rate            REAL    NOT NULL CHECK (win_rate >= 0.0 AND win_rate <= 100.0),
    pick_rate           REAL    NOT NULL CHECK (pick_rate >= 0.0 AND pick_rate <= 100.0),
    pro_pick_count      INTEGER NOT NULL DEFAULT 0 CHECK (pro_pick_count >= 0),
    pro_win_count       INTEGER NOT NULL DEFAULT 0 CHECK (pro_win_count >= 0),
    pro_ban_count       INTEGER NOT NULL DEFAULT 0 CHECK (pro_ban_count >= 0),
    pro_win_rate        REAL    CHECK (pro_win_rate IS NULL OR (pro_win_rate >= 0.0 AND pro_win_rate <= 100.0)),
    turbo_pick_count    INTEGER NOT NULL DEFAULT 0 CHECK (turbo_pick_count >= 0),
    turbo_win_count     INTEGER NOT NULL DEFAULT 0 CHECK (turbo_win_count >= 0),
    effectiveness_score REAL    NOT NULL,
    meta_quadrant       TEXT    NOT NULL,
    extracted_at_utc    TEXT    NOT NULL,
    FOREIGN KEY (hero_key)  REFERENCES DIM_HERO(hero_key)   ON DELETE RESTRICT ON UPDATE CASCADE,
    FOREIGN KEY (time_key)  REFERENCES DIM_TIME(time_key)   ON DELETE RESTRICT ON UPDATE CASCADE,
    FOREIGN KEY (patch_key) REFERENCES DIM_PATCH(patch_key) ON DELETE RESTRICT ON UPDATE CASCADE,
    UNIQUE (hero_key, time_key, patch_key)
);

-- ----------------------------------------------------------------------------
-- 5. FACT_HERO_DAILY_TREND: Tabel fakta tren harian 7-hari bawaan OpenDota API
--    Memisahkan secara tegas tren jangka pendek asli API (pub_pick_trend/pub_win_trend)
--    dari snapshot historis lintas-waktu pada FACT_HERO_PERFORMANCE.
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS FACT_HERO_DAILY_TREND (
    trend_key           INTEGER PRIMARY KEY AUTOINCREMENT,
    hero_key            INTEGER NOT NULL,
    snapshot_time_key   INTEGER NOT NULL,
    patch_key           INTEGER NOT NULL,
    day_offset          INTEGER NOT NULL CHECK (day_offset BETWEEN -6 AND 0),
    trend_date          TEXT    NOT NULL,
    daily_pick_count    INTEGER NOT NULL CHECK (daily_pick_count >= 0),
    daily_win_count     INTEGER NOT NULL CHECK (daily_win_count >= 0),
    daily_win_rate      REAL    NOT NULL CHECK (daily_win_rate >= 0.0 AND daily_win_rate <= 100.0),
    is_partial_day      INTEGER NOT NULL DEFAULT 0 CHECK (is_partial_day IN (0, 1)),
    FOREIGN KEY (hero_key)          REFERENCES DIM_HERO(hero_key)   ON DELETE RESTRICT ON UPDATE CASCADE,
    FOREIGN KEY (snapshot_time_key) REFERENCES DIM_TIME(time_key)   ON DELETE RESTRICT ON UPDATE CASCADE,
    FOREIGN KEY (patch_key)         REFERENCES DIM_PATCH(patch_key) ON DELETE RESTRICT ON UPDATE CASCADE,
    UNIQUE (hero_key, snapshot_time_key, day_offset)
);

-- ----------------------------------------------------------------------------
-- 6. ETL_EXECUTION_LOG: Audit trail eksekusi pipeline untuk ketertelusuran
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ETL_EXECUTION_LOG (
    run_id              INTEGER PRIMARY KEY AUTOINCREMENT,
    run_timestamp_utc   TEXT    NOT NULL,
    snapshot_date       TEXT    NOT NULL,
    active_patch        TEXT    NOT NULL,
    heroes_extracted    INTEGER NOT NULL,
    heroes_loaded       INTEGER NOT NULL,
    trend_rows_loaded   INTEGER NOT NULL,
    status              TEXT    NOT NULL CHECK (status IN ('SUCCESS', 'FAILED')),
    notes               TEXT
);

-- ----------------------------------------------------------------------------
-- Indeks analitik untuk mempercepat query OLAP / agregasi BI
-- ----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_fact_perf_hero      ON FACT_HERO_PERFORMANCE(hero_key);
CREATE INDEX IF NOT EXISTS idx_fact_perf_time      ON FACT_HERO_PERFORMANCE(time_key);
CREATE INDEX IF NOT EXISTS idx_fact_perf_patch     ON FACT_HERO_PERFORMANCE(patch_key);
CREATE INDEX IF NOT EXISTS idx_fact_perf_quadrant  ON FACT_HERO_PERFORMANCE(meta_quadrant);
CREATE INDEX IF NOT EXISTS idx_fact_trend_hero     ON FACT_HERO_DAILY_TREND(hero_key);
CREATE INDEX IF NOT EXISTS idx_fact_trend_date     ON FACT_HERO_DAILY_TREND(trend_date);

-- ----------------------------------------------------------------------------
-- Analytical Views untuk kebutuhan query BI & pelaporan
-- ----------------------------------------------------------------------------
CREATE VIEW IF NOT EXISTS VW_HERO_PERFORMANCE_LATEST AS
SELECT
    t.snapshot_date,
    p.patch_version,
    p.patch_date,
    h.hero_id,
    h.hero_name,
    h.primary_attribute,
    h.attack_type,
    h.primary_role,
    h.roles,
    f.pick_count,
    f.win_count,
    f.loss_count,
    f.win_rate,
    f.pick_rate,
    f.pro_pick_count,
    f.pro_win_count,
    f.pro_ban_count,
    f.effectiveness_score,
    f.meta_quadrant
FROM FACT_HERO_PERFORMANCE f
JOIN DIM_HERO  h ON f.hero_key  = h.hero_key
JOIN DIM_TIME  t ON f.time_key  = t.time_key
JOIN DIM_PATCH p ON f.patch_key = p.patch_key
WHERE t.time_key = (SELECT MAX(time_key) FROM DIM_TIME);
