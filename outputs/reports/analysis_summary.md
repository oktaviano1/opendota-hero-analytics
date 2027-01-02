# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2027-01-02`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `33` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,468,763 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,046,876 pertandingan
- **Rata-rata Win Rate:** 50.19% (Median: 50.20%, Std: 2.43%)
- **Rentang Win Rate:** 43.51% (Nature's Prophet) s.d. 56.48% (Visage)
- **Median Pick Rate:** 7.15% (Tertinggi: 27.98% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.1239`, Spearman `rho = -0.1214` (Korelasi linear negatif sangat lemah (r=-0.1239); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 35 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 35 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 29 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 29 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 852,399 | 27.98% | 50.26% | Meta Dominant |
| 2 | Pudge | Strength | 780,787 | 25.63% | 48.53% | Popular Underperformer |
| 3 | Lion | Intelligence | 632,196 | 20.75% | 48.73% | Popular Underperformer |
| 4 | Sniper | Agility | 590,588 | 19.38% | 49.77% | Popular Underperformer |
| 5 | Earthshaker | Strength | 543,816 | 17.85% | 50.72% | Meta Dominant |
| 6 | Windranger | Universal | 534,674 | 17.55% | 49.19% | Popular Underperformer |
| 7 | Rubick | Intelligence | 501,182 | 16.45% | 47.54% | Popular Underperformer |
| 8 | Invoker | Intelligence | 472,295 | 15.50% | 47.86% | Popular Underperformer |
| 9 | Monkey King | Agility | 467,828 | 15.35% | 50.32% | Meta Dominant |
| 10 | Witch Doctor | Intelligence | 461,150 | 15.14% | 50.92% | Meta Dominant |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Visage | Universal | 56.48% | 64,613 | 2.12% | Hidden Gem / Specialist |
| 2 | Meepo | Universal | 56.31% | 81,801 | 2.68% | Hidden Gem / Specialist |
| 3 | Lone Druid | Agility | 55.90% | 40,371 | 1.32% | Hidden Gem / Specialist |
| 4 | Omniknight | Strength | 55.61% | 248,619 | 8.16% | Meta Dominant |
| 5 | Spectre | Agility | 54.57% | 247,238 | 8.11% | Meta Dominant |
| 6 | Abaddon | Universal | 54.56% | 341,311 | 11.20% | Meta Dominant |
| 7 | Elder Titan | Strength | 54.42% | 58,457 | 1.92% | Hidden Gem / Specialist |
| 8 | Chen | Intelligence | 54.38% | 49,793 | 1.63% | Hidden Gem / Specialist |
| 9 | Wraith King | Strength | 54.31% | 383,803 | 12.60% | Meta Dominant |
| 10 | Riki | Agility | 53.93% | 277,208 | 9.10% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 780,787 | 25.63% | 48.53% |
| 2 | Lion | 632,196 | 20.75% | 48.73% |
| 3 | Sniper | 590,588 | 19.38% | 49.77% |
| 4 | Windranger | 534,674 | 17.55% | 49.19% |
| 5 | Rubick | 501,182 | 16.45% | 47.54% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Earthshaker | 50.72% | 0.0654% | 524,059 |
| 2 | Tiny | 48.49% | 0.1114% | 304,953 |
| 3 | Viper | 48.48% | 0.1389% | 244,536 |
| 4 | Sand King | 52.90% | 0.1474% | 336,705 |
| 5 | Lifestealer | 50.20% | 0.1542% | 299,510 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.62% | 6.74% | 4,723,063 |
| Strength | 36 | 50.42% | 7.66% | 8,400,705 |
| Agility | 34 | 50.08% | 7.91% | 8,191,017 |
| Intelligence | 35 | 49.76% | 8.58% | 9,153,978 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.62% | 8.48% | 10,076,101 |
| Initiator | 12 | 50.60% | 6.68% | 2,442,324 |
| Disabler | 3 | 50.21% | 12.04% | 1,100,945 |
| Durable | 2 | 50.15% | 2.84% | 172,935 |
| Carry | 66 | 49.98% | 7.77% | 15,621,838 |
| Nuker | 5 | 48.82% | 5.91% | 900,094 |
| Escape | 1 | 48.63% | 5.07% | 154,526 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 33 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
