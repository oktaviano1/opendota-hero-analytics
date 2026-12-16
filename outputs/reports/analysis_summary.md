# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-16`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `16` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 29,056,637 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,905,664 pertandingan
- **Rata-rata Win Rate:** 49.65% (Median: 49.76%, Std: 2.34%)
- **Rentang Win Rate:** 42.38% (Nature's Prophet) s.d. 55.81% (Abaddon)
- **Median Pick Rate:** 6.62% (Tertinggi: 50.37% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.1972`, Spearman `rho = 0.3365` (Korelasi linear positif sangat lemah (r=0.1972); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,463,549 | 50.37% | 48.33% | Popular Underperformer |
| 2 | Pudge | Strength | 761,046 | 26.19% | 49.45% | Popular Underperformer |
| 3 | Sniper | Agility | 588,937 | 20.27% | 50.39% | Meta Dominant |
| 4 | Lion | Intelligence | 575,691 | 19.81% | 49.54% | Popular Underperformer |
| 5 | Earthshaker | Strength | 499,326 | 17.18% | 51.00% | Meta Dominant |
| 6 | Monkey King | Agility | 490,033 | 16.86% | 50.97% | Meta Dominant |
| 7 | Windranger | Universal | 472,241 | 16.25% | 50.75% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 466,353 | 16.05% | 50.93% | Meta Dominant |
| 9 | Rubick | Intelligence | 458,892 | 15.79% | 48.34% | Popular Underperformer |
| 10 | Axe | Strength | 434,667 | 14.96% | 49.75% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.81% | 309,341 | 10.65% | Meta Dominant |
| 2 | Wraith King | Strength | 54.48% | 378,488 | 13.03% | Meta Dominant |
| 3 | Omniknight | Strength | 54.25% | 193,676 | 6.67% | Meta Dominant |
| 4 | Riki | Agility | 54.24% | 293,603 | 10.10% | Meta Dominant |
| 5 | Spectre | Agility | 53.71% | 231,207 | 7.96% | Meta Dominant |
| 6 | Shadow Shaman | Intelligence | 53.52% | 394,062 | 13.56% | Meta Dominant |
| 7 | Dazzle | Universal | 53.43% | 227,809 | 7.84% | Meta Dominant |
| 8 | Silencer | Intelligence | 53.17% | 313,952 | 10.80% | Meta Dominant |
| 9 | Bloodseeker | Agility | 53.09% | 152,479 | 5.25% | Hidden Gem / Specialist |
| 10 | Nyx Assassin | Universal | 53.05% | 199,430 | 6.86% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 1,463,549 | 50.37% | 48.33% |
| 2 | Pudge | 761,046 | 26.19% | 49.45% |
| 3 | Lion | 575,691 | 19.81% | 49.54% |
| 4 | Rubick | 458,892 | 15.79% | 48.34% |
| 5 | Axe | 434,667 | 14.96% | 49.75% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Bristleback | 50.06% | 0.1229% | 244,745 |
| 2 | Undying | 49.88% | 0.1416% | 242,179 |
| 3 | Mirana | 50.80% | 0.1452% | 205,584 |
| 4 | Magnus | 49.98% | 0.1639% | 332,326 |
| 5 | Ogre Magi | 50.51% | 0.1691% | 388,001 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.80% | 6.07% | 4,058,908 |
| Intelligence | 35 | 49.65% | 8.90% | 9,054,403 |
| Strength | 36 | 49.64% | 7.65% | 8,001,724 |
| Agility | 34 | 49.56% | 8.04% | 7,941,602 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.24% | 12.09% | 1,053,478 |
| Support | 39 | 50.10% | 8.71% | 9,874,114 |
| Initiator | 12 | 49.68% | 6.33% | 2,207,414 |
| Carry | 66 | 49.56% | 7.67% | 14,716,422 |
| Escape | 1 | 49.16% | 4.64% | 134,905 |
| Durable | 2 | 48.01% | 3.65% | 212,272 |
| Nuker | 5 | 47.65% | 5.91% | 858,032 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 16 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
