# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-22`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `22` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,025,439 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,802,544 pertandingan
- **Rata-rata Win Rate:** 49.60% (Median: 49.71%, Std: 2.33%)
- **Rentang Win Rate:** 42.10% (Nature's Prophet) s.d. 55.88% (Abaddon)
- **Median Pick Rate:** 6.92% (Tertinggi: 34.93% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2600`, Spearman `rho = 0.3360` (Korelasi linear positif lemah (r=0.2600); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 978,876 | 34.93% | 50.57% | Meta Dominant |
| 2 | Pudge | Strength | 721,196 | 25.73% | 49.09% | Popular Underperformer |
| 3 | Sniper | Agility | 569,388 | 20.32% | 50.16% | Meta Dominant |
| 4 | Lion | Intelligence | 561,744 | 20.04% | 49.31% | Popular Underperformer |
| 5 | Earthshaker | Strength | 487,961 | 17.41% | 50.84% | Meta Dominant |
| 6 | Windranger | Universal | 466,921 | 16.66% | 50.35% | Meta Dominant |
| 7 | Monkey King | Agility | 456,445 | 16.29% | 50.98% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 452,862 | 16.16% | 50.73% | Meta Dominant |
| 9 | Rubick | Intelligence | 443,141 | 15.81% | 48.15% | Popular Underperformer |
| 10 | Axe | Strength | 428,667 | 15.30% | 49.76% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.88% | 297,424 | 10.61% | Meta Dominant |
| 2 | Omniknight | Strength | 54.56% | 201,072 | 7.17% | Meta Dominant |
| 3 | Wraith King | Strength | 54.14% | 374,317 | 13.36% | Meta Dominant |
| 4 | Riki | Agility | 54.02% | 269,390 | 9.61% | Meta Dominant |
| 5 | Spectre | Agility | 53.96% | 219,936 | 7.85% | Meta Dominant |
| 6 | Meepo | Universal | 53.86% | 69,713 | 2.49% | Hidden Gem / Specialist |
| 7 | Shadow Shaman | Intelligence | 53.35% | 387,350 | 13.82% | Meta Dominant |
| 8 | Dazzle | Universal | 53.27% | 221,996 | 7.92% | Meta Dominant |
| 9 | Silencer | Intelligence | 52.99% | 299,974 | 10.70% | Meta Dominant |
| 10 | Visage | Universal | 52.80% | 50,127 | 1.79% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 721,196 | 25.73% | 49.09% |
| 2 | Lion | 561,744 | 20.04% | 49.31% |
| 3 | Rubick | 443,141 | 15.81% | 48.15% |
| 4 | Axe | 428,667 | 15.30% | 49.76% |
| 5 | Invoker | 423,946 | 15.13% | 48.94% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Earthshaker | 50.84% | 0.0647% | 474,458 |
| 2 | Wraith King | 54.14% | 0.1017% | 364,241 |
| 3 | Monkey King | 50.98% | 0.1111% | 444,605 |
| 4 | Witch Doctor | 51.65% | 0.1212% | 402,107 |
| 5 | Ancient Apparition | 52.17% | 0.1215% | 259,572 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.83% | 6.26% | 4,037,321 |
| Strength | 36 | 49.62% | 7.84% | 7,905,090 |
| Intelligence | 35 | 49.53% | 8.54% | 8,377,910 |
| Agility | 34 | 49.50% | 8.09% | 7,705,118 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.10% | 8.40% | 9,175,989 |
| Disabler | 3 | 49.95% | 11.94% | 1,004,050 |
| Initiator | 12 | 49.66% | 6.47% | 2,174,738 |
| Carry | 66 | 49.50% | 7.84% | 14,496,728 |
| Escape | 1 | 48.72% | 4.80% | 134,515 |
| Durable | 2 | 48.11% | 3.69% | 206,691 |
| Nuker | 5 | 47.49% | 5.94% | 832,728 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 22 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
