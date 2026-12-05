# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-05`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `5` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 31,981,211 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,198,121 pertandingan
- **Rata-rata Win Rate:** 49.55% (Median: 49.73%, Std: 2.34%)
- **Rentang Win Rate:** 42.22% (Nature's Prophet) s.d. 54.90% (Abaddon)
- **Median Pick Rate:** 6.29% (Tertinggi: 26.34% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3078`, Spearman `rho = 0.3586` (Korelasi linear positif lemah (r=0.3078); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 37 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 27 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 44 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 842,360 | 26.34% | 49.26% | Popular Underperformer |
| 2 | Lion | Intelligence | 696,177 | 21.77% | 48.96% | Popular Underperformer |
| 3 | Sniper | Agility | 682,346 | 21.34% | 50.76% | Meta Dominant |
| 4 | Earthshaker | Strength | 609,248 | 19.05% | 50.54% | Meta Dominant |
| 5 | Rubick | Intelligence | 566,002 | 17.70% | 48.70% | Popular Underperformer |
| 6 | Phantom Assassin | Agility | 561,841 | 17.57% | 50.57% | Meta Dominant |
| 7 | Windranger | Universal | 536,326 | 16.77% | 50.01% | Meta Dominant |
| 8 | Monkey King | Agility | 532,586 | 16.65% | 51.00% | Meta Dominant |
| 9 | Witch Doctor | Intelligence | 524,903 | 16.41% | 51.73% | Meta Dominant |
| 10 | Invoker | Intelligence | 509,509 | 15.93% | 49.46% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 54.90% | 434,863 | 13.60% | Meta Dominant |
| 2 | Wraith King | Strength | 54.53% | 430,051 | 13.45% | Meta Dominant |
| 3 | Spectre | Agility | 54.36% | 267,484 | 8.36% | Meta Dominant |
| 4 | Meepo | Universal | 54.00% | 75,955 | 2.38% | Hidden Gem / Specialist |
| 5 | Omniknight | Strength | 53.93% | 253,110 | 7.91% | Meta Dominant |
| 6 | Riki | Agility | 53.78% | 414,463 | 12.96% | Meta Dominant |
| 7 | Dazzle | Universal | 53.31% | 309,615 | 9.68% | Meta Dominant |
| 8 | Lich | Intelligence | 52.95% | 326,835 | 10.22% | Meta Dominant |
| 9 | Troll Warlord | Agility | 52.88% | 177,832 | 5.56% | Hidden Gem / Specialist |
| 10 | Shadow Shaman | Intelligence | 52.86% | 466,951 | 14.60% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 842,360 | 26.34% | 49.26% |
| 2 | Lion | 696,177 | 21.77% | 48.96% |
| 3 | Rubick | 566,002 | 17.70% | 48.70% |
| 4 | Invoker | 509,509 | 15.93% | 49.46% |
| 5 | Axe | 498,630 | 15.59% | 49.77% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Lifestealer | 50.24% | 0.0488% | 320,346 |
| 2 | Crystal Maiden | 52.44% | 0.0791% | 434,158 |
| 3 | Witch Doctor | 51.73% | 0.0967% | 505,912 |
| 4 | Phantom Assassin | 50.60% | 0.0979% | 541,309 |
| 5 | Sniper | 50.75% | 0.1060% | 654,396 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.65% | 6.62% | 4,870,790 |
| Agility | 34 | 49.57% | 8.24% | 8,964,216 |
| Intelligence | 34 | 49.53% | 8.30% | 9,022,990 |
| Strength | 36 | 49.49% | 7.92% | 9,123,215 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.07% | 8.38% | 10,190,167 |
| Disabler | 3 | 49.89% | 12.59% | 1,207,551 |
| Carry | 66 | 49.47% | 7.81% | 16,481,869 |
| Escape | 1 | 49.36% | 5.64% | 180,369 |
| Initiator | 12 | 49.34% | 6.87% | 2,636,286 |
| Durable | 2 | 48.20% | 3.46% | 221,329 |
| Nuker | 5 | 47.65% | 6.65% | 1,063,640 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 5 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
