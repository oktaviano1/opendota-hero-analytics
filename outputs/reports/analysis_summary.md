# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-21`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `21` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 27,934,424 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,793,442 pertandingan
- **Rata-rata Win Rate:** 49.60% (Median: 49.71%, Std: 2.34%)
- **Rentang Win Rate:** 42.12% (Nature's Prophet) s.d. 55.95% (Abaddon)
- **Median Pick Rate:** 6.86% (Tertinggi: 36.36% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2587`, Spearman `rho = 0.3441` (Korelasi linear positif lemah (r=0.2587); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 39 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 25 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,015,619 | 36.36% | 50.40% | Meta Dominant |
| 2 | Pudge | Strength | 720,045 | 25.78% | 49.11% | Popular Underperformer |
| 3 | Sniper | Agility | 567,630 | 20.32% | 50.15% | Meta Dominant |
| 4 | Lion | Intelligence | 559,346 | 20.02% | 49.34% | Popular Underperformer |
| 5 | Earthshaker | Strength | 485,757 | 17.39% | 50.90% | Meta Dominant |
| 6 | Windranger | Universal | 464,023 | 16.61% | 50.39% | Meta Dominant |
| 7 | Monkey King | Agility | 457,715 | 16.39% | 51.04% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 451,517 | 16.16% | 50.84% | Meta Dominant |
| 9 | Rubick | Intelligence | 440,817 | 15.78% | 48.09% | Popular Underperformer |
| 10 | Axe | Strength | 426,435 | 15.27% | 49.72% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.95% | 296,116 | 10.60% | Meta Dominant |
| 2 | Omniknight | Strength | 54.50% | 197,241 | 7.06% | Meta Dominant |
| 3 | Wraith King | Strength | 54.17% | 372,032 | 13.32% | Meta Dominant |
| 4 | Riki | Agility | 54.12% | 270,548 | 9.69% | Meta Dominant |
| 5 | Meepo | Universal | 53.91% | 69,228 | 2.48% | Hidden Gem / Specialist |
| 6 | Spectre | Agility | 53.90% | 218,048 | 7.81% | Meta Dominant |
| 7 | Shadow Shaman | Intelligence | 53.32% | 386,212 | 13.83% | Meta Dominant |
| 8 | Dazzle | Universal | 53.25% | 222,195 | 7.95% | Meta Dominant |
| 9 | Silencer | Intelligence | 53.05% | 298,942 | 10.70% | Meta Dominant |
| 10 | Nyx Assassin | Universal | 52.76% | 195,008 | 6.98% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 720,045 | 25.78% | 49.11% |
| 2 | Lion | 559,346 | 20.02% | 49.34% |
| 3 | Rubick | 440,817 | 15.78% | 48.09% |
| 4 | Axe | 426,435 | 15.27% | 49.72% |
| 5 | Invoker | 423,538 | 15.16% | 48.96% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Earthshaker | 50.89% | 0.0805% | 472,786 |
| 2 | Shadow Fiend | 47.29% | 0.0932% | 286,406 |
| 3 | Wraith King | 54.15% | 0.1124% | 362,370 |
| 4 | Anti-Mage | 48.10% | 0.1125% | 350,524 |
| 5 | Pudge | 49.11% | 0.1155% | 699,865 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.82% | 6.24% | 4,011,659 |
| Strength | 36 | 49.59% | 7.82% | 7,859,250 |
| Intelligence | 35 | 49.54% | 8.58% | 8,388,665 |
| Agility | 34 | 49.51% | 8.08% | 7,674,850 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.08% | 8.43% | 9,180,077 |
| Disabler | 3 | 49.96% | 11.97% | 1,003,350 |
| Initiator | 12 | 49.63% | 6.45% | 2,163,491 |
| Carry | 66 | 49.50% | 7.82% | 14,419,791 |
| Escape | 1 | 48.87% | 4.77% | 133,383 |
| Durable | 2 | 48.09% | 3.68% | 205,769 |
| Nuker | 5 | 47.54% | 5.93% | 828,563 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 21 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
