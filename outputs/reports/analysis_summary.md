# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-14`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `14` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,964,563 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,096,456 pertandingan
- **Rata-rata Win Rate:** 49.64% (Median: 49.75%, Std: 2.34%)
- **Rentang Win Rate:** 42.20% (Nature's Prophet) s.d. 55.71% (Abaddon)
- **Median Pick Rate:** 6.57% (Tertinggi: 37.18% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2283`, Spearman `rho = 0.3327` (Korelasi linear positif lemah (r=0.2283); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 39 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 25 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,151,402 | 37.18% | 47.86% | Popular Underperformer |
| 2 | Pudge | Strength | 807,245 | 26.07% | 49.41% | Popular Underperformer |
| 3 | Sniper | Agility | 636,040 | 20.54% | 50.62% | Meta Dominant |
| 4 | Lion | Intelligence | 621,872 | 20.08% | 49.51% | Popular Underperformer |
| 5 | Earthshaker | Strength | 538,130 | 17.38% | 50.88% | Meta Dominant |
| 6 | Monkey King | Agility | 536,207 | 17.32% | 50.94% | Meta Dominant |
| 7 | Windranger | Universal | 508,337 | 16.42% | 50.55% | Meta Dominant |
| 8 | Rubick | Intelligence | 498,808 | 16.11% | 48.47% | Popular Underperformer |
| 9 | Phantom Assassin | Agility | 498,576 | 16.10% | 50.65% | Meta Dominant |
| 10 | Axe | Strength | 470,598 | 15.20% | 49.73% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.71% | 342,018 | 11.05% | Meta Dominant |
| 2 | Wraith King | Strength | 54.44% | 406,783 | 13.14% | Meta Dominant |
| 3 | Omniknight | Strength | 54.28% | 216,086 | 6.98% | Meta Dominant |
| 4 | Riki | Agility | 54.08% | 321,752 | 10.39% | Meta Dominant |
| 5 | Spectre | Agility | 54.00% | 248,685 | 8.03% | Meta Dominant |
| 6 | Dazzle | Universal | 53.49% | 250,586 | 8.09% | Meta Dominant |
| 7 | Shadow Shaman | Intelligence | 53.46% | 422,401 | 13.64% | Meta Dominant |
| 8 | Meepo | Universal | 53.19% | 69,974 | 2.26% | Hidden Gem / Specialist |
| 9 | Silencer | Intelligence | 53.11% | 340,040 | 10.98% | Meta Dominant |
| 10 | Nyx Assassin | Universal | 53.04% | 217,097 | 7.01% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 1,151,402 | 37.18% | 47.86% |
| 2 | Pudge | 807,245 | 26.07% | 49.41% |
| 3 | Lion | 621,872 | 20.08% | 49.51% |
| 4 | Rubick | 498,808 | 16.11% | 48.47% |
| 5 | Axe | 470,598 | 15.20% | 49.73% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Faceless Void | 50.72% | 0.1115% | 281,662 |
| 2 | Axe | 49.70% | 0.1501% | 437,231 |
| 3 | Omniknight | 54.23% | 0.1835% | 200,568 |
| 4 | Slardar | 50.39% | 0.1945% | 221,198 |
| 5 | Anti-Mage | 48.09% | 0.1959% | 369,878 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.78% | 6.16% | 4,390,170 |
| Intelligence | 35 | 49.64% | 8.66% | 9,382,236 |
| Strength | 36 | 49.60% | 7.76% | 8,645,971 |
| Agility | 34 | 49.58% | 8.12% | 8,546,186 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.21% | 12.11% | 1,125,370 |
| Support | 39 | 50.11% | 8.53% | 10,297,695 |
| Initiator | 12 | 49.65% | 6.45% | 2,396,556 |
| Carry | 66 | 49.54% | 7.74% | 15,815,326 |
| Escape | 1 | 49.17% | 4.83% | 149,485 |
| Durable | 2 | 47.97% | 3.78% | 233,968 |
| Nuker | 5 | 47.72% | 6.11% | 946,163 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 14 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
