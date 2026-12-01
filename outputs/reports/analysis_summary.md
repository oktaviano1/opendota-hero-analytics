# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-01`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `2` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 37,739,160 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,773,916 pertandingan
- **Rata-rata Win Rate:** 49.55% (Median: 49.66%, Std: 2.33%)
- **Rentang Win Rate:** 42.06% (Nature's Prophet) s.d. 54.69% (Abaddon)
- **Median Pick Rate:** 6.43% (Tertinggi: 26.90% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3028`, Spearman `rho = 0.3510` (Korelasi linear positif lemah (r=0.3028); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 34 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 20 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 30 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 43 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 1,015,111 | 26.90% | 49.08% | Popular Underperformer |
| 2 | Lion | Intelligence | 842,498 | 22.32% | 48.91% | Popular Underperformer |
| 3 | Sniper | Agility | 793,304 | 21.02% | 50.63% | Meta Dominant |
| 4 | Earthshaker | Strength | 746,689 | 19.79% | 50.76% | Meta Dominant |
| 5 | Phantom Assassin | Agility | 724,003 | 19.18% | 50.46% | Meta Dominant |
| 6 | Rubick | Intelligence | 695,944 | 18.44% | 48.76% | Popular Underperformer |
| 7 | Witch Doctor | Intelligence | 628,276 | 16.65% | 51.60% | Meta Dominant |
| 8 | Windranger | Universal | 623,323 | 16.52% | 49.93% | Popular Underperformer |
| 9 | Invoker | Intelligence | 622,400 | 16.49% | 49.37% | Popular Underperformer |
| 10 | Ogre Magi | Strength | 580,179 | 15.37% | 50.29% | Meta Dominant |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 54.69% | 559,165 | 14.82% | Meta Dominant |
| 2 | Wraith King | Strength | 54.52% | 500,292 | 13.26% | Meta Dominant |
| 3 | Spectre | Agility | 54.34% | 312,642 | 8.28% | Meta Dominant |
| 4 | Omniknight | Strength | 54.03% | 269,879 | 7.15% | Meta Dominant |
| 5 | Meepo | Universal | 53.88% | 96,891 | 2.57% | Hidden Gem / Specialist |
| 6 | Riki | Agility | 53.44% | 553,876 | 14.68% | Meta Dominant |
| 7 | Dazzle | Universal | 53.29% | 389,855 | 10.33% | Meta Dominant |
| 8 | Troll Warlord | Agility | 53.26% | 190,373 | 5.04% | Hidden Gem / Specialist |
| 9 | Vengeful Spirit | Agility | 52.97% | 328,924 | 8.72% | Meta Dominant |
| 10 | Grimstroke | Intelligence | 52.97% | 328,336 | 8.70% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 1,015,111 | 26.90% | 49.08% |
| 2 | Lion | 842,498 | 22.32% | 48.91% |
| 3 | Rubick | 695,944 | 18.44% | 48.76% |
| 4 | Windranger | 623,323 | 16.52% | 49.93% |
| 5 | Invoker | 622,400 | 16.49% | 49.37% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Vengeful Spirit | 53.07% | 0.0762% | 294,695 |
| 2 | Crystal Maiden | 52.52% | 0.0779% | 494,868 |
| 3 | Lich | 52.85% | 0.0915% | 358,697 |
| 4 | Luna | 49.32% | 0.0970% | 387,189 |
| 5 | Windranger | 49.90% | 0.0993% | 564,272 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.66% | 6.74% | 5,848,105 |
| Intelligence | 34 | 49.57% | 8.38% | 10,752,195 |
| Agility | 34 | 49.54% | 8.19% | 10,507,117 |
| Strength | 36 | 49.48% | 7.83% | 10,631,743 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.12% | 8.51% | 12,210,999 |
| Disabler | 3 | 49.86% | 12.90% | 1,460,857 |
| Initiator | 12 | 49.52% | 6.68% | 3,025,846 |
| Carry | 66 | 49.41% | 7.75% | 19,307,031 |
| Escape | 1 | 49.23% | 5.79% | 218,472 |
| Durable | 2 | 48.05% | 3.02% | 228,279 |
| Nuker | 5 | 47.67% | 6.82% | 1,287,676 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 2 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
