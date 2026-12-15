# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-15`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `15` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 31,586,954 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,158,695 pertandingan
- **Rata-rata Win Rate:** 49.64% (Median: 49.75%, Std: 2.33%)
- **Rentang Win Rate:** 42.32% (Nature's Prophet) s.d. 55.74% (Abaddon)
- **Median Pick Rate:** 6.61% (Tertinggi: 43.79% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2151`, Spearman `rho = 0.3383` (Korelasi linear positif lemah (r=0.2151); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 39 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 25 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,383,320 | 43.79% | 48.18% | Popular Underperformer |
| 2 | Pudge | Strength | 826,258 | 26.16% | 49.41% | Popular Underperformer |
| 3 | Sniper | Agility | 643,280 | 20.37% | 50.51% | Meta Dominant |
| 4 | Lion | Intelligence | 629,402 | 19.93% | 49.52% | Popular Underperformer |
| 5 | Earthshaker | Strength | 546,860 | 17.31% | 50.92% | Meta Dominant |
| 6 | Monkey King | Agility | 541,859 | 17.15% | 50.99% | Meta Dominant |
| 7 | Windranger | Universal | 515,693 | 16.33% | 50.67% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 506,985 | 16.05% | 50.80% | Meta Dominant |
| 9 | Rubick | Intelligence | 503,128 | 15.93% | 48.37% | Popular Underperformer |
| 10 | Axe | Strength | 476,258 | 15.08% | 49.73% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.74% | 342,559 | 10.85% | Meta Dominant |
| 2 | Wraith King | Strength | 54.49% | 413,102 | 13.08% | Meta Dominant |
| 3 | Omniknight | Strength | 54.23% | 215,244 | 6.81% | Meta Dominant |
| 4 | Riki | Agility | 54.15% | 323,312 | 10.24% | Meta Dominant |
| 5 | Spectre | Agility | 53.84% | 252,150 | 7.98% | Meta Dominant |
| 6 | Shadow Shaman | Intelligence | 53.54% | 429,285 | 13.59% | Meta Dominant |
| 7 | Dazzle | Universal | 53.42% | 252,404 | 7.99% | Meta Dominant |
| 8 | Silencer | Intelligence | 53.12% | 343,299 | 10.87% | Meta Dominant |
| 9 | Visage | Universal | 53.05% | 54,270 | 1.72% | Hidden Gem / Specialist |
| 10 | Bloodseeker | Agility | 53.02% | 163,191 | 5.17% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 1,383,320 | 43.79% | 48.18% |
| 2 | Pudge | 826,258 | 26.16% | 49.41% |
| 3 | Lion | 629,402 | 19.93% | 49.52% |
| 4 | Rubick | 503,128 | 15.93% | 48.37% |
| 5 | Axe | 476,258 | 15.08% | 49.73% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Faceless Void | 50.70% | 0.1007% | 276,006 |
| 2 | Ogre Magi | 50.50% | 0.1670% | 398,332 |
| 3 | Slark | 49.82% | 0.1845% | 331,598 |
| 4 | Mirana | 50.78% | 0.1849% | 212,567 |
| 5 | Witch Doctor | 52.07% | 0.1873% | 413,702 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.78% | 6.13% | 4,450,751 |
| Intelligence | 35 | 49.64% | 8.78% | 9,704,111 |
| Strength | 36 | 49.62% | 7.70% | 8,755,299 |
| Agility | 34 | 49.57% | 8.08% | 8,676,793 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.19% | 12.11% | 1,147,711 |
| Support | 39 | 50.11% | 8.62% | 10,619,291 |
| Initiator | 12 | 49.65% | 6.39% | 2,422,052 |
| Carry | 66 | 49.54% | 7.71% | 16,066,741 |
| Escape | 1 | 49.24% | 4.73% | 149,367 |
| Durable | 2 | 47.94% | 3.71% | 234,178 |
| Nuker | 5 | 47.69% | 6.00% | 947,614 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 15 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
