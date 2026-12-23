# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-23`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `23` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,200,773 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,820,077 pertandingan
- **Rata-rata Win Rate:** 49.61% (Median: 49.73%, Std: 2.31%)
- **Rentang Win Rate:** 42.23% (Nature's Prophet) s.d. 55.82% (Abaddon)
- **Median Pick Rate:** 6.90% (Tertinggi: 33.75% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2556`, Spearman `rho = 0.3247` (Korelasi linear positif lemah (r=0.2556); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 20 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 44 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 951,863 | 33.75% | 50.72% | Meta Dominant |
| 2 | Pudge | Strength | 724,407 | 25.69% | 49.02% | Popular Underperformer |
| 3 | Sniper | Agility | 572,784 | 20.31% | 50.14% | Meta Dominant |
| 4 | Lion | Intelligence | 565,818 | 20.06% | 49.28% | Popular Underperformer |
| 5 | Earthshaker | Strength | 491,624 | 17.43% | 50.80% | Meta Dominant |
| 6 | Windranger | Universal | 470,817 | 16.70% | 50.42% | Meta Dominant |
| 7 | Monkey King | Agility | 457,241 | 16.21% | 51.05% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 454,989 | 16.13% | 50.62% | Meta Dominant |
| 9 | Rubick | Intelligence | 446,456 | 15.83% | 48.14% | Popular Underperformer |
| 10 | Axe | Strength | 433,107 | 15.36% | 49.78% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.82% | 299,923 | 10.64% | Meta Dominant |
| 2 | Omniknight | Strength | 54.52% | 205,013 | 7.27% | Meta Dominant |
| 3 | Wraith King | Strength | 54.18% | 377,626 | 13.39% | Meta Dominant |
| 4 | Riki | Agility | 53.99% | 268,609 | 9.52% | Meta Dominant |
| 5 | Spectre | Agility | 53.94% | 222,028 | 7.87% | Meta Dominant |
| 6 | Meepo | Universal | 53.90% | 70,459 | 2.50% | Hidden Gem / Specialist |
| 7 | Shadow Shaman | Intelligence | 53.34% | 390,533 | 13.85% | Meta Dominant |
| 8 | Dazzle | Universal | 53.30% | 222,916 | 7.90% | Meta Dominant |
| 9 | Silencer | Intelligence | 53.09% | 301,675 | 10.70% | Meta Dominant |
| 10 | Nyx Assassin | Universal | 52.67% | 195,184 | 6.92% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 724,407 | 25.69% | 49.02% |
| 2 | Lion | 565,818 | 20.06% | 49.28% |
| 3 | Rubick | 446,456 | 15.83% | 48.14% |
| 4 | Axe | 433,107 | 15.36% | 49.78% |
| 5 | Invoker | 426,044 | 15.11% | 48.84% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Wraith King | 54.15% | 0.0968% | 367,622 |
| 2 | Earthshaker | 50.80% | 0.1003% | 478,942 |
| 3 | Ancient Apparition | 52.20% | 0.1007% | 261,409 |
| 4 | Pudge | 49.05% | 0.1048% | 704,609 |
| 5 | Shadow Shaman | 53.36% | 0.1188% | 378,697 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.82% | 6.28% | 4,073,372 |
| Strength | 36 | 49.64% | 7.86% | 7,979,843 |
| Intelligence | 35 | 49.54% | 8.50% | 8,393,066 |
| Agility | 34 | 49.52% | 8.09% | 7,754,492 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.09% | 8.37% | 9,200,437 |
| Disabler | 3 | 49.84% | 11.91% | 1,007,274 |
| Initiator | 12 | 49.76% | 6.49% | 2,197,845 |
| Carry | 66 | 49.51% | 7.85% | 14,613,954 |
| Escape | 1 | 48.81% | 4.77% | 134,610 |
| Durable | 2 | 48.09% | 3.70% | 208,617 |
| Nuker | 5 | 47.49% | 5.94% | 838,036 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 23 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
