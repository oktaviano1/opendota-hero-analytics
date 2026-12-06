# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-06`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `6` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,305,967 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,030,597 pertandingan
- **Rata-rata Win Rate:** 49.56% (Median: 49.72%, Std: 2.33%)
- **Rentang Win Rate:** 42.29% (Nature's Prophet) s.d. 55.05% (Abaddon)
- **Median Pick Rate:** 6.26% (Tertinggi: 26.19% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3089`, Spearman `rho = 0.3620` (Korelasi linear positif lemah (r=0.3089); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 44 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 793,582 | 26.19% | 49.31% | Popular Underperformer |
| 2 | Lion | Intelligence | 652,594 | 21.53% | 49.11% | Popular Underperformer |
| 3 | Sniper | Agility | 641,557 | 21.17% | 50.74% | Meta Dominant |
| 4 | Earthshaker | Strength | 570,478 | 18.82% | 50.58% | Meta Dominant |
| 5 | Rubick | Intelligence | 526,989 | 17.39% | 48.68% | Popular Underperformer |
| 6 | Phantom Assassin | Agility | 521,252 | 17.20% | 50.58% | Meta Dominant |
| 7 | Monkey King | Agility | 519,146 | 17.13% | 50.96% | Meta Dominant |
| 8 | Windranger | Universal | 508,979 | 16.79% | 50.08% | Meta Dominant |
| 9 | Witch Doctor | Intelligence | 492,122 | 16.24% | 51.77% | Meta Dominant |
| 10 | Invoker | Intelligence | 477,360 | 15.75% | 49.48% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.05% | 400,642 | 13.22% | Meta Dominant |
| 2 | Wraith King | Strength | 54.48% | 405,512 | 13.38% | Meta Dominant |
| 3 | Spectre | Agility | 54.44% | 251,613 | 8.30% | Meta Dominant |
| 4 | Meepo | Universal | 54.21% | 71,828 | 2.37% | Hidden Gem / Specialist |
| 5 | Omniknight | Strength | 53.93% | 241,416 | 7.97% | Meta Dominant |
| 6 | Riki | Agility | 53.83% | 377,316 | 12.45% | Meta Dominant |
| 7 | Dazzle | Universal | 53.18% | 289,334 | 9.55% | Meta Dominant |
| 8 | Lich | Intelligence | 52.89% | 307,953 | 10.16% | Meta Dominant |
| 9 | Shadow Shaman | Intelligence | 52.88% | 437,342 | 14.43% | Meta Dominant |
| 10 | Ancient Apparition | Intelligence | 52.83% | 336,998 | 11.12% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 793,582 | 26.19% | 49.31% |
| 2 | Lion | 652,594 | 21.53% | 49.11% |
| 3 | Rubick | 526,989 | 17.39% | 48.68% |
| 4 | Invoker | 477,360 | 15.75% | 49.48% |
| 5 | Axe | 473,350 | 15.62% | 49.76% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Witch Doctor | 51.77% | 0.0898% | 484,083 |
| 2 | Sniper | 50.74% | 0.1027% | 630,530 |
| 3 | Ancient Apparition | 52.84% | 0.1030% | 331,466 |
| 4 | Juggernaut | 50.03% | 0.1084% | 413,854 |
| 5 | Phantom Assassin | 50.59% | 0.1224% | 512,703 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.66% | 6.61% | 4,605,962 |
| Agility | 34 | 49.59% | 8.26% | 8,506,559 |
| Intelligence | 34 | 49.54% | 8.27% | 8,517,173 |
| Strength | 36 | 49.48% | 7.95% | 8,676,273 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.06% | 8.34% | 9,604,533 |
| Disabler | 3 | 49.93% | 12.51% | 1,137,281 |
| Carry | 66 | 49.48% | 7.83% | 15,659,994 |
| Escape | 1 | 49.42% | 5.62% | 170,308 |
| Initiator | 12 | 49.31% | 6.90% | 2,510,213 |
| Durable | 2 | 48.16% | 3.59% | 217,869 |
| Nuker | 5 | 47.72% | 6.64% | 1,005,769 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 6 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
