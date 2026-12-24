# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-24`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `24` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,530,550 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,853,055 pertandingan
- **Rata-rata Win Rate:** 49.76% (Median: 49.84%, Std: 2.22%)
- **Rentang Win Rate:** 42.45% (Nature's Prophet) s.d. 54.59% (Omniknight)
- **Median Pick Rate:** 6.90% (Tertinggi: 32.66% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.1662`, Spearman `rho = 0.1990` (Korelasi linear positif sangat lemah (r=0.1662); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 35 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 24 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 29 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 40 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 931,713 | 32.66% | 50.83% | Meta Dominant |
| 2 | Pudge | Strength | 731,836 | 25.65% | 49.02% | Popular Underperformer |
| 3 | Lion | Intelligence | 581,574 | 20.38% | 48.77% | Popular Underperformer |
| 4 | Sniper | Agility | 576,923 | 20.22% | 50.04% | Meta Dominant |
| 5 | Earthshaker | Strength | 497,685 | 17.44% | 50.81% | Meta Dominant |
| 6 | Windranger | Universal | 477,972 | 16.75% | 50.50% | Meta Dominant |
| 7 | Monkey King | Agility | 459,060 | 16.09% | 50.92% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 456,134 | 15.99% | 50.45% | Meta Dominant |
| 9 | Rubick | Intelligence | 452,549 | 15.86% | 48.31% | Popular Underperformer |
| 10 | Axe | Strength | 435,102 | 15.25% | 49.57% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Omniknight | Strength | 54.59% | 209,969 | 7.36% | Meta Dominant |
| 2 | Meepo | Universal | 54.33% | 71,946 | 2.52% | Hidden Gem / Specialist |
| 3 | Wraith King | Strength | 54.10% | 379,513 | 13.30% | Meta Dominant |
| 4 | Riki | Agility | 54.06% | 270,110 | 9.47% | Meta Dominant |
| 5 | Spectre | Agility | 54.04% | 225,529 | 7.90% | Meta Dominant |
| 6 | Abaddon | Universal | 53.98% | 317,248 | 11.12% | Meta Dominant |
| 7 | Visage | Universal | 53.39% | 51,846 | 1.82% | Hidden Gem / Specialist |
| 8 | Shadow Shaman | Intelligence | 53.38% | 396,502 | 13.90% | Meta Dominant |
| 9 | Dazzle | Universal | 53.38% | 225,779 | 7.91% | Meta Dominant |
| 10 | Silencer | Intelligence | 53.18% | 304,810 | 10.68% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 731,836 | 25.65% | 49.02% |
| 2 | Lion | 581,574 | 20.38% | 48.77% |
| 3 | Rubick | 452,549 | 15.86% | 48.31% |
| 4 | Axe | 435,102 | 15.25% | 49.57% |
| 5 | Invoker | 430,621 | 15.09% | 48.98% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Earthshaker | 50.78% | 0.0999% | 483,967 |
| 2 | Shadow Shaman | 53.37% | 0.1291% | 383,809 |
| 3 | Pudge | 49.00% | 0.1329% | 710,844 |
| 4 | Crystal Maiden | 52.35% | 0.1641% | 353,121 |
| 5 | Wraith King | 54.08% | 0.1985% | 368,670 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.03% | 6.33% | 4,156,995 |
| Intelligence | 35 | 49.74% | 8.49% | 8,477,915 |
| Strength | 36 | 49.73% | 7.84% | 8,056,937 |
| Agility | 34 | 49.63% | 8.08% | 7,838,703 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.18% | 8.39% | 9,333,206 |
| Disabler | 3 | 50.07% | 11.89% | 1,017,760 |
| Initiator | 12 | 50.05% | 6.52% | 2,231,409 |
| Carry | 66 | 49.66% | 7.84% | 14,758,312 |
| Escape | 1 | 49.08% | 4.76% | 135,880 |
| Durable | 2 | 48.17% | 3.62% | 206,372 |
| Nuker | 5 | 47.74% | 5.94% | 847,611 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 24 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
