# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-29`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `29` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,495,564 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,049,556 pertandingan
- **Rata-rata Win Rate:** 50.25% (Median: 50.13%, Std: 2.49%)
- **Rentang Win Rate:** 43.44% (Nature's Prophet) s.d. 56.48% (Meepo)
- **Median Pick Rate:** 7.06% (Tertinggi: 29.02% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.1590`, Spearman `rho = -0.1892` (Korelasi linear negatif sangat lemah (r=-0.1590); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 33 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 36 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 31 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 28 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 884,933 | 29.02% | 51.09% | Meta Dominant |
| 2 | Pudge | Strength | 781,561 | 25.63% | 48.98% | Popular Underperformer |
| 3 | Lion | Intelligence | 657,780 | 21.57% | 47.41% | Popular Underperformer |
| 4 | Sniper | Agility | 599,682 | 19.66% | 49.32% | Popular Underperformer |
| 5 | Earthshaker | Strength | 538,099 | 17.65% | 51.05% | Meta Dominant |
| 6 | Windranger | Universal | 522,641 | 17.14% | 50.22% | Meta Dominant |
| 7 | Rubick | Intelligence | 493,051 | 16.17% | 48.30% | Popular Underperformer |
| 8 | Ogre Magi | Strength | 490,704 | 16.09% | 47.27% | Popular Underperformer |
| 9 | Monkey King | Agility | 476,535 | 15.63% | 50.56% | Meta Dominant |
| 10 | Invoker | Intelligence | 465,018 | 15.25% | 48.89% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Meepo | Universal | 56.48% | 79,064 | 2.59% | Hidden Gem / Specialist |
| 2 | Visage | Universal | 56.35% | 62,700 | 2.06% | Hidden Gem / Specialist |
| 3 | Omniknight | Strength | 55.36% | 238,955 | 7.84% | Meta Dominant |
| 4 | Chen | Intelligence | 54.92% | 48,435 | 1.59% | Hidden Gem / Specialist |
| 5 | Spectre | Agility | 54.68% | 247,842 | 8.13% | Meta Dominant |
| 6 | Elder Titan | Strength | 54.58% | 58,132 | 1.91% | Hidden Gem / Specialist |
| 7 | Riki | Agility | 54.24% | 279,352 | 9.16% | Meta Dominant |
| 8 | Lycan | Strength | 54.13% | 131,925 | 4.33% | Hidden Gem / Specialist |
| 9 | Lone Druid | Agility | 54.06% | 40,385 | 1.32% | Hidden Gem / Specialist |
| 10 | Brewmaster | Universal | 53.96% | 61,422 | 2.01% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 781,561 | 25.63% | 48.98% |
| 2 | Lion | 657,780 | 21.57% | 47.41% |
| 3 | Sniper | 599,682 | 19.66% | 49.32% |
| 4 | Rubick | 493,051 | 16.17% | 48.30% |
| 5 | Ogre Magi | 490,704 | 16.09% | 47.27% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Spectre | 54.69% | 0.1729% | 239,356 |
| 2 | Phantom Assassin | 49.75% | 0.1786% | 442,948 |
| 3 | Riki | 54.30% | 0.1968% | 269,756 |
| 4 | Weaver | 51.04% | 0.2305% | 253,990 |
| 5 | Crystal Maiden | 52.49% | 0.2386% | 381,827 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.88% | 6.63% | 4,651,733 |
| Intelligence | 35 | 50.29% | 8.54% | 9,113,359 |
| Strength | 36 | 50.03% | 7.69% | 8,439,421 |
| Agility | 34 | 50.01% | 8.00% | 8,291,051 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.89% | 6.56% | 2,400,819 |
| Disabler | 3 | 50.71% | 11.95% | 1,093,239 |
| Support | 39 | 50.62% | 8.55% | 10,164,685 |
| Carry | 66 | 50.05% | 7.75% | 15,597,268 |
| Escape | 1 | 49.59% | 4.91% | 149,831 |
| Nuker | 5 | 48.92% | 5.94% | 906,141 |
| Durable | 2 | 48.60% | 3.01% | 183,581 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 29 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
