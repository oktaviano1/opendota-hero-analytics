# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-30`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `30` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,842,801 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,084,280 pertandingan
- **Rata-rata Win Rate:** 50.20% (Median: 50.07%, Std: 2.40%)
- **Rentang Win Rate:** 43.41% (Nature's Prophet) s.d. 56.36% (Meepo)
- **Median Pick Rate:** 7.10% (Tertinggi: 28.69% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.1334`, Spearman `rho = -0.1600` (Korelasi linear negatif sangat lemah (r=-0.1334); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 30 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 36 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 34 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 28 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 884,887 | 28.69% | 50.91% | Meta Dominant |
| 2 | Pudge | Strength | 790,523 | 25.63% | 48.89% | Popular Underperformer |
| 3 | Lion | Intelligence | 658,438 | 21.35% | 47.80% | Popular Underperformer |
| 4 | Sniper | Agility | 604,393 | 19.60% | 49.44% | Popular Underperformer |
| 5 | Earthshaker | Strength | 547,042 | 17.74% | 51.06% | Meta Dominant |
| 6 | Windranger | Universal | 531,141 | 17.22% | 49.88% | Popular Underperformer |
| 7 | Rubick | Intelligence | 501,236 | 16.25% | 48.11% | Popular Underperformer |
| 8 | Ogre Magi | Strength | 487,234 | 15.80% | 48.02% | Popular Underperformer |
| 9 | Monkey King | Agility | 480,672 | 15.58% | 50.59% | Meta Dominant |
| 10 | Invoker | Intelligence | 472,568 | 15.32% | 48.62% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Meepo | Universal | 56.36% | 80,632 | 2.61% | Hidden Gem / Specialist |
| 2 | Visage | Universal | 56.29% | 64,370 | 2.09% | Hidden Gem / Specialist |
| 3 | Omniknight | Strength | 55.51% | 244,402 | 7.92% | Meta Dominant |
| 4 | Spectre | Agility | 54.69% | 250,858 | 8.13% | Meta Dominant |
| 5 | Chen | Intelligence | 54.65% | 49,263 | 1.60% | Hidden Gem / Specialist |
| 6 | Elder Titan | Strength | 54.41% | 59,258 | 1.92% | Hidden Gem / Specialist |
| 7 | Lone Druid | Agility | 54.28% | 40,607 | 1.32% | Hidden Gem / Specialist |
| 8 | Riki | Agility | 54.14% | 280,859 | 9.11% | Meta Dominant |
| 9 | Wraith King | Strength | 54.00% | 391,430 | 12.69% | Meta Dominant |
| 10 | Lycan | Strength | 53.74% | 137,222 | 4.45% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 790,523 | 25.63% | 48.89% |
| 2 | Lion | 658,438 | 21.35% | 47.80% |
| 3 | Sniper | 604,393 | 19.60% | 49.44% |
| 4 | Windranger | 531,141 | 17.22% | 49.88% |
| 5 | Rubick | 501,236 | 16.25% | 48.11% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Spectre | 54.71% | 0.1861% | 242,491 |
| 2 | Phantom Assassin | 49.79% | 0.1941% | 445,313 |
| 3 | Axe | 48.98% | 0.2181% | 428,453 |
| 4 | Weaver | 51.07% | 0.2485% | 258,134 |
| 5 | Monkey King | 50.61% | 0.2571% | 464,887 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.77% | 6.66% | 4,723,432 |
| Intelligence | 35 | 50.12% | 8.55% | 9,227,127 |
| Strength | 36 | 50.10% | 7.68% | 8,530,327 |
| Agility | 34 | 50.01% | 7.97% | 8,361,915 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.76% | 6.58% | 2,435,684 |
| Support | 39 | 50.60% | 8.53% | 10,258,888 |
| Disabler | 3 | 50.57% | 11.97% | 1,107,232 |
| Carry | 66 | 49.99% | 7.76% | 15,789,371 |
| Escape | 1 | 49.31% | 4.95% | 152,534 |
| Durable | 2 | 49.05% | 2.97% | 183,383 |
| Nuker | 5 | 48.90% | 5.94% | 915,709 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 30 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
