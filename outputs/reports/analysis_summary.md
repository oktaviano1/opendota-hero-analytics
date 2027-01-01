# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2027-01-01`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `32` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,500,882 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,050,088 pertandingan
- **Rata-rata Win Rate:** 50.19% (Median: 50.11%, Std: 2.38%)
- **Rentang Win Rate:** 43.49% (Nature's Prophet) s.d. 56.42% (Visage)
- **Median Pick Rate:** 7.10% (Tertinggi: 28.15% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.1282`, Spearman `rho = -0.1406` (Korelasi linear negatif sangat lemah (r=-0.1282); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 30 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 38 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 34 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 26 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 858,679 | 28.15% | 50.48% | Meta Dominant |
| 2 | Pudge | Strength | 779,850 | 25.57% | 48.65% | Popular Underperformer |
| 3 | Lion | Intelligence | 637,802 | 20.91% | 48.41% | Popular Underperformer |
| 4 | Sniper | Agility | 593,027 | 19.44% | 49.69% | Popular Underperformer |
| 5 | Earthshaker | Strength | 543,151 | 17.81% | 50.82% | Meta Dominant |
| 6 | Windranger | Universal | 531,245 | 17.42% | 49.38% | Popular Underperformer |
| 7 | Rubick | Intelligence | 498,758 | 16.35% | 47.71% | Popular Underperformer |
| 8 | Monkey King | Agility | 472,029 | 15.48% | 50.42% | Meta Dominant |
| 9 | Invoker | Intelligence | 470,612 | 15.43% | 48.11% | Popular Underperformer |
| 10 | Ogre Magi | Strength | 465,424 | 15.26% | 49.24% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Visage | Universal | 56.42% | 64,743 | 2.12% | Hidden Gem / Specialist |
| 2 | Meepo | Universal | 56.21% | 81,473 | 2.67% | Hidden Gem / Specialist |
| 3 | Omniknight | Strength | 55.62% | 246,059 | 8.07% | Meta Dominant |
| 4 | Lone Druid | Agility | 55.30% | 40,197 | 1.32% | Hidden Gem / Specialist |
| 5 | Spectre | Agility | 54.59% | 247,684 | 8.12% | Meta Dominant |
| 6 | Chen | Intelligence | 54.47% | 49,433 | 1.62% | Hidden Gem / Specialist |
| 7 | Elder Titan | Strength | 54.36% | 58,696 | 1.92% | Hidden Gem / Specialist |
| 8 | Wraith King | Strength | 54.17% | 385,715 | 12.65% | Meta Dominant |
| 9 | Riki | Agility | 54.04% | 277,147 | 9.09% | Meta Dominant |
| 10 | Bloodseeker | Agility | 53.57% | 162,866 | 5.34% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 779,850 | 25.57% | 48.65% |
| 2 | Lion | 637,802 | 20.91% | 48.41% |
| 3 | Sniper | 593,027 | 19.44% | 49.69% |
| 4 | Windranger | 531,245 | 17.42% | 49.38% |
| 5 | Rubick | 498,758 | 16.35% | 47.71% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Axe | 49.03% | 0.1577% | 422,218 |
| 2 | Legion Commander | 51.25% | 0.1824% | 403,205 |
| 3 | Phantom Lancer | 52.00% | 0.1939% | 267,486 |
| 4 | Spectre | 54.60% | 0.1944% | 240,164 |
| 5 | Sand King | 53.01% | 0.2113% | 333,676 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.66% | 6.71% | 4,708,975 |
| Strength | 36 | 50.32% | 7.67% | 8,420,644 |
| Agility | 34 | 50.05% | 7.93% | 8,228,001 |
| Intelligence | 35 | 49.88% | 8.56% | 9,143,262 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.65% | 6.65% | 2,432,254 |
| Support | 39 | 50.62% | 8.49% | 10,095,241 |
| Disabler | 3 | 50.35% | 12.00% | 1,098,241 |
| Carry | 66 | 49.98% | 7.77% | 15,643,288 |
| Durable | 2 | 49.73% | 2.90% | 176,762 |
| Nuker | 5 | 48.86% | 5.91% | 901,848 |
| Escape | 1 | 48.82% | 5.02% | 153,248 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 32 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
