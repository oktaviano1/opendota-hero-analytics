# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-20`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `20` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 27,091,849 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,709,185 pertandingan
- **Rata-rata Win Rate:** 49.60% (Median: 49.71%, Std: 2.34%)
- **Rentang Win Rate:** 42.23% (Nature's Prophet) s.d. 55.90% (Abaddon)
- **Median Pick Rate:** 6.77% (Tertinggi: 38.10% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2539`, Spearman `rho = 0.3418` (Korelasi linear positif lemah (r=0.2539); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,032,294 | 38.10% | 50.20% | Meta Dominant |
| 2 | Pudge | Strength | 699,799 | 25.83% | 49.17% | Popular Underperformer |
| 3 | Sniper | Agility | 549,126 | 20.27% | 50.17% | Meta Dominant |
| 4 | Lion | Intelligence | 540,310 | 19.94% | 49.37% | Popular Underperformer |
| 5 | Earthshaker | Strength | 470,032 | 17.35% | 50.87% | Meta Dominant |
| 6 | Windranger | Universal | 448,501 | 16.55% | 50.40% | Meta Dominant |
| 7 | Monkey King | Agility | 448,025 | 16.54% | 51.08% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 437,063 | 16.13% | 50.90% | Meta Dominant |
| 9 | Rubick | Intelligence | 426,414 | 15.74% | 48.10% | Popular Underperformer |
| 10 | Axe | Strength | 412,556 | 15.23% | 49.79% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.90% | 286,453 | 10.57% | Meta Dominant |
| 2 | Omniknight | Strength | 54.45% | 187,648 | 6.93% | Meta Dominant |
| 3 | Wraith King | Strength | 54.16% | 359,688 | 13.28% | Meta Dominant |
| 4 | Riki | Agility | 54.12% | 263,840 | 9.74% | Meta Dominant |
| 5 | Spectre | Agility | 53.86% | 210,886 | 7.78% | Meta Dominant |
| 6 | Meepo | Universal | 53.75% | 66,688 | 2.46% | Hidden Gem / Specialist |
| 7 | Shadow Shaman | Intelligence | 53.34% | 372,979 | 13.77% | Meta Dominant |
| 8 | Dazzle | Universal | 53.30% | 216,172 | 7.98% | Meta Dominant |
| 9 | Silencer | Intelligence | 52.92% | 288,790 | 10.66% | Meta Dominant |
| 10 | Visage | Universal | 52.88% | 47,954 | 1.77% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 699,799 | 25.83% | 49.17% |
| 2 | Lion | 540,310 | 19.94% | 49.37% |
| 3 | Rubick | 426,414 | 15.74% | 48.10% |
| 4 | Axe | 412,556 | 15.23% | 49.79% |
| 5 | Invoker | 410,750 | 15.16% | 48.97% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Ancient Apparition | 52.14% | 0.0879% | 251,113 |
| 2 | Earthshaker | 50.88% | 0.0882% | 457,246 |
| 3 | Anti-Mage | 48.06% | 0.0971% | 339,190 |
| 4 | Crystal Maiden | 52.49% | 0.1087% | 335,801 |
| 5 | Shadow Fiend | 47.32% | 0.1330% | 277,440 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.79% | 6.23% | 3,881,225 |
| Strength | 36 | 49.60% | 7.80% | 7,607,817 |
| Intelligence | 35 | 49.54% | 8.61% | 8,165,824 |
| Agility | 34 | 49.53% | 8.07% | 7,436,983 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.06% | 8.45% | 8,929,934 |
| Disabler | 3 | 50.02% | 12.00% | 975,197 |
| Initiator | 12 | 49.65% | 6.45% | 2,096,116 |
| Carry | 66 | 49.51% | 7.81% | 13,956,953 |
| Escape | 1 | 48.88% | 4.77% | 129,119 |
| Durable | 2 | 48.08% | 3.71% | 201,065 |
| Nuker | 5 | 47.51% | 5.93% | 803,465 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 20 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
