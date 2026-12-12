# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-12`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `12` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 31,723,243 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,172,324 pertandingan
- **Rata-rata Win Rate:** 49.62% (Median: 49.73%, Std: 2.34%)
- **Rentang Win Rate:** 42.15% (Nature's Prophet) s.d. 55.63% (Abaddon)
- **Median Pick Rate:** 6.56% (Tertinggi: 26.01% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2626`, Spearman `rho = 0.3292` (Korelasi linear positif lemah (r=0.2626); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 20 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 44 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 825,069 | 26.01% | 49.43% | Popular Underperformer |
| 2 | Bex | Intelligence | 686,431 | 21.64% | 46.98% | Popular Underperformer |
| 3 | Sniper | Agility | 660,627 | 20.82% | 50.68% | Meta Dominant |
| 4 | Lion | Intelligence | 648,242 | 20.43% | 49.40% | Popular Underperformer |
| 5 | Earthshaker | Strength | 560,549 | 17.67% | 50.88% | Meta Dominant |
| 6 | Monkey King | Agility | 558,642 | 17.61% | 50.92% | Meta Dominant |
| 7 | Windranger | Universal | 526,279 | 16.59% | 50.29% | Meta Dominant |
| 8 | Rubick | Intelligence | 520,985 | 16.42% | 48.60% | Popular Underperformer |
| 9 | Phantom Assassin | Agility | 514,015 | 16.20% | 50.47% | Meta Dominant |
| 10 | Axe | Strength | 488,794 | 15.41% | 49.69% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.63% | 364,365 | 11.49% | Meta Dominant |
| 2 | Wraith King | Strength | 54.44% | 420,709 | 13.26% | Meta Dominant |
| 3 | Spectre | Agility | 54.33% | 255,333 | 8.05% | Meta Dominant |
| 4 | Omniknight | Strength | 54.14% | 232,374 | 7.33% | Meta Dominant |
| 5 | Riki | Agility | 53.96% | 342,333 | 10.79% | Meta Dominant |
| 6 | Meepo | Universal | 53.73% | 72,637 | 2.29% | Hidden Gem / Specialist |
| 7 | Shadow Shaman | Intelligence | 53.45% | 437,080 | 13.78% | Meta Dominant |
| 8 | Dazzle | Universal | 53.34% | 267,585 | 8.44% | Meta Dominant |
| 9 | Visage | Universal | 53.18% | 54,178 | 1.71% | Hidden Gem / Specialist |
| 10 | Silencer | Intelligence | 53.14% | 353,523 | 11.14% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 825,069 | 26.01% | 49.43% |
| 2 | Bex | 686,431 | 21.64% | 46.98% |
| 3 | Lion | 648,242 | 20.43% | 49.40% |
| 4 | Rubick | 520,985 | 16.42% | 48.60% |
| 5 | Axe | 488,794 | 15.41% | 49.69% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Faceless Void | 50.75% | 0.0855% | 282,519 |
| 2 | Dragon Knight | 50.34% | 0.1238% | 297,536 |
| 3 | Drow Ranger | 48.69% | 0.1311% | 366,217 |
| 4 | Ursa | 48.81% | 0.1456% | 252,145 |
| 5 | Abaddon | 55.58% | 0.1518% | 333,649 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.75% | 6.29% | 4,590,081 |
| Agility | 34 | 49.63% | 8.19% | 8,837,828 |
| Intelligence | 35 | 49.60% | 8.37% | 9,293,342 |
| Strength | 36 | 49.56% | 7.88% | 9,001,992 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.10% | 8.31% | 10,278,120 |
| Disabler | 3 | 50.09% | 12.18% | 1,159,409 |
| Initiator | 12 | 49.55% | 6.59% | 2,508,637 |
| Carry | 66 | 49.52% | 7.81% | 16,359,280 |
| Escape | 1 | 49.18% | 5.09% | 161,546 |
| Durable | 2 | 48.00% | 3.90% | 247,592 |
| Nuker | 5 | 47.78% | 6.36% | 1,008,659 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 12 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
