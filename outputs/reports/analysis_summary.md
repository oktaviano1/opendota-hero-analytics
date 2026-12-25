# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-25`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `25` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,502,975 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,850,298 pertandingan
- **Rata-rata Win Rate:** 49.88% (Median: 49.83%, Std: 2.21%)
- **Rentang Win Rate:** 42.61% (Nature's Prophet) s.d. 54.78% (Meepo)
- **Median Pick Rate:** 6.92% (Tertinggi: 31.83% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.0872`, Spearman `rho = 0.1036` (Korelasi linear positif sangat lemah (r=0.0872); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 33 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 26 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 31 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 38 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 907,381 | 31.83% | 51.02% | Meta Dominant |
| 2 | Pudge | Strength | 732,615 | 25.70% | 49.04% | Popular Underperformer |
| 3 | Lion | Intelligence | 590,826 | 20.73% | 48.35% | Popular Underperformer |
| 4 | Sniper | Agility | 572,198 | 20.07% | 49.75% | Popular Underperformer |
| 5 | Earthshaker | Strength | 498,974 | 17.51% | 50.88% | Meta Dominant |
| 6 | Windranger | Universal | 480,489 | 16.86% | 50.58% | Meta Dominant |
| 7 | Monkey King | Agility | 455,160 | 15.97% | 50.90% | Meta Dominant |
| 8 | Rubick | Intelligence | 454,382 | 15.94% | 48.43% | Popular Underperformer |
| 9 | Phantom Assassin | Agility | 450,218 | 15.80% | 50.34% | Meta Dominant |
| 10 | Invoker | Intelligence | 431,575 | 15.14% | 49.00% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Meepo | Universal | 54.78% | 72,246 | 2.53% | Hidden Gem / Specialist |
| 2 | Omniknight | Strength | 54.68% | 212,940 | 7.47% | Meta Dominant |
| 3 | Spectre | Agility | 54.18% | 227,910 | 8.00% | Meta Dominant |
| 4 | Riki | Agility | 54.11% | 268,580 | 9.42% | Meta Dominant |
| 5 | Wraith King | Strength | 54.00% | 374,830 | 13.15% | Meta Dominant |
| 6 | Visage | Universal | 53.92% | 53,228 | 1.87% | Hidden Gem / Specialist |
| 7 | Lycan | Strength | 53.46% | 112,430 | 3.94% | Hidden Gem / Specialist |
| 8 | Dazzle | Universal | 53.44% | 226,254 | 7.94% | Meta Dominant |
| 9 | Shadow Shaman | Intelligence | 53.42% | 398,053 | 13.97% | Meta Dominant |
| 10 | Silencer | Intelligence | 53.23% | 306,340 | 10.75% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 732,615 | 25.70% | 49.04% |
| 2 | Lion | 590,826 | 20.73% | 48.35% |
| 3 | Sniper | 572,198 | 20.07% | 49.75% |
| 4 | Rubick | 454,382 | 15.94% | 48.43% |
| 5 | Invoker | 431,575 | 15.14% | 49.00% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Pudge | 49.02% | 0.1546% | 712,124 |
| 2 | Crystal Maiden | 52.36% | 0.1746% | 354,751 |
| 3 | Magnus | 49.99% | 0.1810% | 342,028 |
| 4 | Shadow Shaman | 53.43% | 0.1898% | 386,088 |
| 5 | Wraith King | 54.03% | 0.2290% | 363,669 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.23% | 6.41% | 4,199,231 |
| Intelligence | 35 | 49.89% | 8.50% | 8,480,603 |
| Strength | 36 | 49.77% | 7.80% | 8,001,078 |
| Agility | 34 | 49.72% | 8.07% | 7,822,063 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.27% | 8.43% | 9,374,007 |
| Initiator | 12 | 50.25% | 6.52% | 2,228,502 |
| Disabler | 3 | 50.25% | 11.92% | 1,018,883 |
| Carry | 66 | 49.76% | 7.81% | 14,700,378 |
| Escape | 1 | 49.36% | 4.79% | 136,622 |
| Durable | 2 | 48.20% | 3.45% | 196,570 |
| Nuker | 5 | 48.03% | 5.95% | 848,013 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 25 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
