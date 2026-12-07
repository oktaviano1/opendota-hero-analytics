# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-07`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `7` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 31,600,036 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,160,004 pertandingan
- **Rata-rata Win Rate:** 49.56% (Median: 49.69%, Std: 2.33%)
- **Rentang Win Rate:** 42.21% (Nature's Prophet) s.d. 55.15% (Abaddon)
- **Median Pick Rate:** 6.33% (Tertinggi: 26.00% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3064`, Spearman `rho = 0.3640` (Korelasi linear positif lemah (r=0.3064); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 44 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 821,501 | 26.00% | 49.32% | Popular Underperformer |
| 2 | Lion | Intelligence | 672,992 | 21.30% | 49.19% | Popular Underperformer |
| 3 | Sniper | Agility | 669,205 | 21.18% | 50.78% | Meta Dominant |
| 4 | Earthshaker | Strength | 584,030 | 18.48% | 50.68% | Meta Dominant |
| 5 | Monkey King | Agility | 553,362 | 17.51% | 50.81% | Meta Dominant |
| 6 | Rubick | Intelligence | 537,431 | 17.01% | 48.62% | Popular Underperformer |
| 7 | Phantom Assassin | Agility | 534,657 | 16.92% | 50.48% | Meta Dominant |
| 8 | Windranger | Universal | 528,871 | 16.74% | 50.05% | Meta Dominant |
| 9 | Witch Doctor | Intelligence | 504,219 | 15.96% | 51.77% | Meta Dominant |
| 10 | Axe | Strength | 495,270 | 15.67% | 49.79% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.15% | 406,568 | 12.87% | Meta Dominant |
| 2 | Spectre | Agility | 54.48% | 260,333 | 8.24% | Meta Dominant |
| 3 | Wraith King | Strength | 54.46% | 425,186 | 13.46% | Meta Dominant |
| 4 | Meepo | Universal | 54.35% | 74,223 | 2.35% | Hidden Gem / Specialist |
| 5 | Omniknight | Strength | 53.89% | 250,216 | 7.92% | Meta Dominant |
| 6 | Riki | Agility | 53.82% | 379,520 | 12.01% | Meta Dominant |
| 7 | Dazzle | Universal | 53.14% | 293,119 | 9.28% | Meta Dominant |
| 8 | Shadow Shaman | Intelligence | 52.96% | 452,254 | 14.31% | Meta Dominant |
| 9 | Visage | Universal | 52.92% | 55,057 | 1.74% | Hidden Gem / Specialist |
| 10 | Silencer | Intelligence | 52.84% | 358,544 | 11.35% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 821,501 | 26.00% | 49.32% |
| 2 | Lion | 672,992 | 21.30% | 49.19% |
| 3 | Rubick | 537,431 | 17.01% | 48.62% |
| 4 | Axe | 495,270 | 15.67% | 49.79% |
| 5 | Invoker | 489,942 | 15.50% | 49.45% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Sniper | 50.79% | 0.0543% | 640,962 |
| 2 | Ancient Apparition | 52.82% | 0.0858% | 339,300 |
| 3 | Witch Doctor | 51.77% | 0.0906% | 485,369 |
| 4 | Juggernaut | 50.03% | 0.1076% | 424,363 |
| 5 | Lion | 49.19% | 0.1174% | 646,292 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.67% | 6.54% | 4,754,049 |
| Agility | 34 | 49.60% | 8.28% | 8,892,428 |
| Intelligence | 34 | 49.53% | 8.24% | 8,849,652 |
| Strength | 36 | 49.49% | 8.00% | 9,103,907 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.07% | 8.29% | 9,951,929 |
| Disabler | 3 | 49.91% | 12.41% | 1,176,234 |
| Carry | 66 | 49.48% | 7.87% | 16,408,411 |
| Escape | 1 | 49.38% | 5.57% | 176,083 |
| Initiator | 12 | 49.33% | 6.86% | 2,599,521 |
| Durable | 2 | 48.15% | 3.76% | 237,686 |
| Nuker | 5 | 47.74% | 6.65% | 1,050,172 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 7 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
