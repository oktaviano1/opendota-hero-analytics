# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-02`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `3` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 39,432,338 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,943,234 pertandingan
- **Rata-rata Win Rate:** 49.55% (Median: 49.69%, Std: 2.33%)
- **Rentang Win Rate:** 42.07% (Nature's Prophet) s.d. 54.79% (Abaddon)
- **Median Pick Rate:** 6.31% (Tertinggi: 26.76% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3050`, Spearman `rho = 0.3540` (Korelasi linear positif lemah (r=0.3050); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 35 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 29 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 44 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 1,055,263 | 26.76% | 49.11% | Popular Underperformer |
| 2 | Lion | Intelligence | 877,734 | 22.26% | 48.91% | Popular Underperformer |
| 3 | Sniper | Agility | 833,431 | 21.14% | 50.68% | Meta Dominant |
| 4 | Earthshaker | Strength | 777,741 | 19.72% | 50.65% | Meta Dominant |
| 5 | Phantom Assassin | Agility | 736,322 | 18.67% | 50.52% | Meta Dominant |
| 6 | Rubick | Intelligence | 723,618 | 18.35% | 48.68% | Popular Underperformer |
| 7 | Witch Doctor | Intelligence | 657,824 | 16.68% | 51.63% | Meta Dominant |
| 8 | Windranger | Universal | 651,985 | 16.53% | 49.94% | Popular Underperformer |
| 9 | Invoker | Intelligence | 648,467 | 16.45% | 49.33% | Popular Underperformer |
| 10 | Axe | Strength | 611,231 | 15.50% | 49.66% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 54.79% | 572,103 | 14.51% | Meta Dominant |
| 2 | Wraith King | Strength | 54.49% | 523,942 | 13.29% | Meta Dominant |
| 3 | Spectre | Agility | 54.30% | 329,644 | 8.36% | Meta Dominant |
| 4 | Omniknight | Strength | 54.04% | 290,991 | 7.38% | Meta Dominant |
| 5 | Meepo | Universal | 53.79% | 99,495 | 2.52% | Hidden Gem / Specialist |
| 6 | Riki | Agility | 53.55% | 556,368 | 14.11% | Meta Dominant |
| 7 | Dazzle | Universal | 53.36% | 405,594 | 10.29% | Meta Dominant |
| 8 | Troll Warlord | Agility | 53.12% | 202,919 | 5.15% | Hidden Gem / Specialist |
| 9 | Vengeful Spirit | Agility | 52.97% | 350,540 | 8.89% | Meta Dominant |
| 10 | Grimstroke | Intelligence | 52.91% | 345,987 | 8.77% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 1,055,263 | 26.76% | 49.11% |
| 2 | Lion | 877,734 | 22.26% | 48.91% |
| 3 | Rubick | 723,618 | 18.35% | 48.68% |
| 4 | Windranger | 651,985 | 16.53% | 49.94% |
| 5 | Invoker | 648,467 | 16.45% | 49.33% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Rubick | 48.72% | 0.0722% | 633,136 |
| 2 | Crystal Maiden | 52.50% | 0.0951% | 495,554 |
| 3 | Lich | 52.83% | 0.0993% | 358,742 |
| 4 | Luna | 49.27% | 0.1067% | 385,700 |
| 5 | Pudge | 49.08% | 0.1102% | 923,453 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.64% | 6.72% | 6,098,828 |
| Intelligence | 34 | 49.56% | 8.36% | 11,214,385 |
| Agility | 34 | 49.55% | 8.20% | 10,994,418 |
| Strength | 36 | 49.49% | 7.84% | 11,124,707 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.12% | 8.50% | 12,730,843 |
| Disabler | 3 | 49.88% | 12.82% | 1,516,428 |
| Initiator | 12 | 49.43% | 6.77% | 3,203,280 |
| Carry | 66 | 49.42% | 7.75% | 20,177,634 |
| Escape | 1 | 49.27% | 5.73% | 225,798 |
| Durable | 2 | 48.09% | 3.12% | 246,361 |
| Nuker | 5 | 47.67% | 6.76% | 1,331,994 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 3 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
