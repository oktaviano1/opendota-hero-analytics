# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-28`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `28` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 29,928,356 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,992,836 pertandingan
- **Rata-rata Win Rate:** 50.19% (Median: 50.10%, Std: 2.43%)
- **Rentang Win Rate:** 43.33% (Nature's Prophet) s.d. 56.18% (Meepo)
- **Median Pick Rate:** 7.05% (Tertinggi: 29.42% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.1221`, Spearman `rho = -0.1501` (Korelasi linear negatif sangat lemah (r=-0.1221); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 31 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 34 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 33 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 30 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 880,479 | 29.42% | 51.22% | Meta Dominant |
| 2 | Pudge | Strength | 767,144 | 25.63% | 49.03% | Popular Underperformer |
| 3 | Lion | Intelligence | 643,903 | 21.51% | 47.43% | Popular Underperformer |
| 4 | Sniper | Agility | 593,341 | 19.83% | 49.34% | Popular Underperformer |
| 5 | Earthshaker | Strength | 525,815 | 17.57% | 51.05% | Meta Dominant |
| 6 | Windranger | Universal | 510,280 | 17.05% | 50.43% | Meta Dominant |
| 7 | Rubick | Intelligence | 481,446 | 16.09% | 48.47% | Popular Underperformer |
| 8 | Ogre Magi | Strength | 479,751 | 16.03% | 47.23% | Popular Underperformer |
| 9 | Monkey King | Agility | 469,704 | 15.69% | 50.73% | Meta Dominant |
| 10 | Phantom Assassin | Agility | 456,699 | 15.26% | 49.83% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Meepo | Universal | 56.18% | 76,825 | 2.57% | Hidden Gem / Specialist |
| 2 | Visage | Universal | 55.92% | 59,902 | 2.00% | Hidden Gem / Specialist |
| 3 | Omniknight | Strength | 55.16% | 231,374 | 7.73% | Meta Dominant |
| 4 | Spectre | Agility | 54.56% | 242,662 | 8.11% | Meta Dominant |
| 5 | Chen | Intelligence | 54.47% | 46,656 | 1.56% | Hidden Gem / Specialist |
| 6 | Riki | Agility | 54.28% | 274,676 | 9.18% | Meta Dominant |
| 7 | Elder Titan | Strength | 54.20% | 56,271 | 1.88% | Hidden Gem / Specialist |
| 8 | Lycan | Strength | 54.09% | 125,633 | 4.20% | Hidden Gem / Specialist |
| 9 | Wraith King | Strength | 53.90% | 384,280 | 12.84% | Meta Dominant |
| 10 | Brewmaster | Universal | 53.76% | 59,190 | 1.98% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 767,144 | 25.63% | 49.03% |
| 2 | Lion | 643,903 | 21.51% | 47.43% |
| 3 | Sniper | 593,341 | 19.83% | 49.34% |
| 4 | Rubick | 481,446 | 16.09% | 48.47% |
| 5 | Ogre Magi | 479,751 | 16.03% | 47.23% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Shadow Shaman | 53.40% | 0.1989% | 410,272 |
| 2 | Riki | 54.30% | 0.2022% | 265,380 |
| 3 | Crystal Maiden | 52.48% | 0.2537% | 374,464 |
| 4 | Weaver | 50.97% | 0.2550% | 247,211 |
| 5 | Faceless Void | 50.92% | 0.2575% | 286,206 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.77% | 6.57% | 4,523,870 |
| Intelligence | 35 | 50.28% | 8.51% | 8,917,429 |
| Strength | 36 | 49.95% | 7.73% | 8,326,772 |
| Agility | 34 | 49.95% | 8.02% | 8,160,285 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.81% | 6.55% | 2,353,655 |
| Disabler | 3 | 50.67% | 11.92% | 1,070,333 |
| Support | 39 | 50.55% | 8.52% | 9,942,668 |
| Carry | 66 | 50.01% | 7.77% | 15,338,488 |
| Escape | 1 | 49.63% | 4.85% | 145,190 |
| Nuker | 5 | 48.73% | 5.95% | 890,404 |
| Durable | 2 | 48.40% | 3.13% | 187,618 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 28 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
