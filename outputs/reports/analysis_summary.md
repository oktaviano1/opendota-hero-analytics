# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-31`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `31` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 31,404,518 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,140,452 pertandingan
- **Rata-rata Win Rate:** 50.21% (Median: 50.13%, Std: 2.38%)
- **Rentang Win Rate:** 43.47% (Nature's Prophet) s.d. 56.56% (Visage)
- **Median Pick Rate:** 7.13% (Tertinggi: 28.34% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.1387`, Spearman `rho = -0.1523` (Korelasi linear negatif sangat lemah (r=-0.1387); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 29 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 36 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 35 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 28 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 890,121 | 28.34% | 50.72% | Meta Dominant |
| 2 | Pudge | Strength | 803,197 | 25.58% | 48.78% | Popular Underperformer |
| 3 | Lion | Intelligence | 664,699 | 21.17% | 48.02% | Popular Underperformer |
| 4 | Sniper | Agility | 612,625 | 19.51% | 49.53% | Popular Underperformer |
| 5 | Earthshaker | Strength | 558,626 | 17.79% | 50.96% | Meta Dominant |
| 6 | Windranger | Universal | 542,871 | 17.29% | 49.63% | Popular Underperformer |
| 7 | Rubick | Intelligence | 511,185 | 16.28% | 47.93% | Popular Underperformer |
| 8 | Ogre Magi | Strength | 489,222 | 15.58% | 48.48% | Popular Underperformer |
| 9 | Monkey King | Agility | 487,882 | 15.54% | 50.48% | Meta Dominant |
| 10 | Invoker | Intelligence | 482,332 | 15.36% | 48.39% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Visage | Universal | 56.56% | 66,059 | 2.10% | Hidden Gem / Specialist |
| 2 | Meepo | Universal | 56.31% | 83,100 | 2.65% | Hidden Gem / Specialist |
| 3 | Omniknight | Strength | 55.66% | 251,067 | 7.99% | Meta Dominant |
| 4 | Lone Druid | Agility | 54.78% | 41,124 | 1.31% | Hidden Gem / Specialist |
| 5 | Spectre | Agility | 54.69% | 254,724 | 8.11% | Meta Dominant |
| 6 | Chen | Intelligence | 54.57% | 50,593 | 1.61% | Hidden Gem / Specialist |
| 7 | Elder Titan | Strength | 54.34% | 60,681 | 1.93% | Hidden Gem / Specialist |
| 8 | Riki | Agility | 54.12% | 284,693 | 9.07% | Meta Dominant |
| 9 | Wraith King | Strength | 54.05% | 397,222 | 12.65% | Meta Dominant |
| 10 | Bloodseeker | Agility | 53.60% | 167,537 | 5.33% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 803,197 | 25.58% | 48.78% |
| 2 | Lion | 664,699 | 21.17% | 48.02% |
| 3 | Sniper | 612,625 | 19.51% | 49.53% |
| 4 | Windranger | 542,871 | 17.29% | 49.63% |
| 5 | Rubick | 511,185 | 16.28% | 47.93% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Spectre | 54.72% | 0.1762% | 246,811 |
| 2 | Axe | 48.98% | 0.2165% | 436,322 |
| 3 | Phantom Assassin | 49.70% | 0.2294% | 451,167 |
| 4 | Undying | 50.56% | 0.2388% | 262,023 |
| 5 | Omniknight | 55.68% | 0.2512% | 243,039 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.74% | 6.69% | 4,829,711 |
| Strength | 36 | 50.21% | 7.68% | 8,685,036 |
| Agility | 34 | 50.03% | 7.95% | 8,490,444 |
| Intelligence | 35 | 50.02% | 8.55% | 9,399,327 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.70% | 6.61% | 2,491,862 |
| Support | 39 | 50.62% | 8.51% | 10,426,118 |
| Disabler | 3 | 50.48% | 11.96% | 1,127,186 |
| Carry | 66 | 50.00% | 7.76% | 16,086,452 |
| Durable | 2 | 49.37% | 2.96% | 185,720 |
| Escape | 1 | 49.03% | 4.97% | 156,218 |
| Nuker | 5 | 48.91% | 5.93% | 930,962 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 31 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
