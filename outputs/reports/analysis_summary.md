# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-13`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `13` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,913,888 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,091,389 pertandingan
- **Rata-rata Win Rate:** 49.63% (Median: 49.70%, Std: 2.34%)
- **Rentang Win Rate:** 42.19% (Nature's Prophet) s.d. 55.74% (Abaddon)
- **Median Pick Rate:** 6.50% (Tertinggi: 30.16% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2441`, Spearman `rho = 0.3304` (Korelasi linear positif lemah (r=0.2441); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 39 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 25 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 932,468 | 30.16% | 47.48% | Popular Underperformer |
| 2 | Pudge | Strength | 805,879 | 26.07% | 49.44% | Popular Underperformer |
| 3 | Sniper | Agility | 638,269 | 20.65% | 50.64% | Meta Dominant |
| 4 | Lion | Intelligence | 626,259 | 20.26% | 49.46% | Popular Underperformer |
| 5 | Earthshaker | Strength | 541,888 | 17.53% | 50.84% | Meta Dominant |
| 6 | Monkey King | Agility | 539,422 | 17.45% | 50.94% | Meta Dominant |
| 7 | Windranger | Universal | 511,284 | 16.54% | 50.38% | Meta Dominant |
| 8 | Rubick | Intelligence | 503,115 | 16.27% | 48.54% | Popular Underperformer |
| 9 | Phantom Assassin | Agility | 497,866 | 16.10% | 50.52% | Meta Dominant |
| 10 | Axe | Strength | 472,146 | 15.27% | 49.70% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.74% | 348,135 | 11.26% | Meta Dominant |
| 2 | Wraith King | Strength | 54.45% | 407,072 | 13.17% | Meta Dominant |
| 3 | Omniknight | Strength | 54.27% | 221,305 | 7.16% | Meta Dominant |
| 4 | Spectre | Agility | 54.19% | 248,990 | 8.05% | Meta Dominant |
| 5 | Riki | Agility | 54.08% | 326,938 | 10.58% | Meta Dominant |
| 6 | Meepo | Universal | 53.49% | 70,176 | 2.27% | Hidden Gem / Specialist |
| 7 | Dazzle | Universal | 53.47% | 255,447 | 8.26% | Meta Dominant |
| 8 | Shadow Shaman | Intelligence | 53.47% | 423,219 | 13.69% | Meta Dominant |
| 9 | Silencer | Intelligence | 53.19% | 342,629 | 11.08% | Meta Dominant |
| 10 | Visage | Universal | 53.03% | 52,853 | 1.71% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 932,468 | 30.16% | 47.48% |
| 2 | Pudge | 805,879 | 26.07% | 49.44% |
| 3 | Lion | 626,259 | 20.26% | 49.46% |
| 4 | Rubick | 503,115 | 16.27% | 48.54% |
| 5 | Axe | 472,146 | 15.27% | 49.70% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Faceless Void | 50.73% | 0.1206% | 276,650 |
| 2 | Dazzle | 53.46% | 0.1543% | 236,676 |
| 3 | Omniknight | 54.21% | 0.1609% | 202,720 |
| 4 | Spirit Breaker | 48.42% | 0.1723% | 362,545 |
| 5 | Monkey King | 50.97% | 0.1853% | 495,371 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.77% | 6.23% | 4,427,300 |
| Intelligence | 35 | 49.63% | 8.53% | 9,230,072 |
| Agility | 34 | 49.61% | 8.15% | 8,570,713 |
| Strength | 36 | 49.57% | 7.80% | 8,685,803 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.15% | 12.15% | 1,127,016 |
| Support | 39 | 50.11% | 8.43% | 10,168,565 |
| Initiator | 12 | 49.62% | 6.51% | 2,415,319 |
| Carry | 66 | 49.53% | 7.77% | 15,851,976 |
| Escape | 1 | 49.14% | 4.95% | 152,977 |
| Durable | 2 | 47.95% | 3.82% | 236,186 |
| Nuker | 5 | 47.75% | 6.22% | 961,849 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 13 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
