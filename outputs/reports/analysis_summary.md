# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-08`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `8` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 31,258,869 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,125,887 pertandingan
- **Rata-rata Win Rate:** 49.56% (Median: 49.74%, Std: 2.34%)
- **Rentang Win Rate:** 42.13% (Nature's Prophet) s.d. 55.24% (Abaddon)
- **Median Pick Rate:** 6.40% (Tertinggi: 26.01% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3081`, Spearman `rho = 0.3632` (Korelasi linear positif lemah (r=0.3081); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 37 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 27 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 812,958 | 26.01% | 49.38% | Popular Underperformer |
| 2 | Lion | Intelligence | 662,076 | 21.18% | 49.22% | Popular Underperformer |
| 3 | Sniper | Agility | 659,439 | 21.10% | 50.77% | Meta Dominant |
| 4 | Earthshaker | Strength | 573,224 | 18.34% | 50.67% | Meta Dominant |
| 5 | Monkey King | Agility | 553,521 | 17.71% | 50.84% | Meta Dominant |
| 6 | Windranger | Universal | 526,168 | 16.83% | 49.99% | Popular Underperformer |
| 7 | Rubick | Intelligence | 525,679 | 16.82% | 48.62% | Popular Underperformer |
| 8 | Phantom Assassin | Agility | 519,608 | 16.62% | 50.43% | Meta Dominant |
| 9 | Witch Doctor | Intelligence | 493,988 | 15.80% | 51.82% | Meta Dominant |
| 10 | Axe | Strength | 486,350 | 15.56% | 49.82% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.24% | 394,508 | 12.62% | Meta Dominant |
| 2 | Spectre | Agility | 54.58% | 256,301 | 8.20% | Meta Dominant |
| 3 | Wraith King | Strength | 54.52% | 418,268 | 13.38% | Meta Dominant |
| 4 | Meepo | Universal | 54.28% | 73,553 | 2.35% | Hidden Gem / Specialist |
| 5 | Omniknight | Strength | 54.07% | 247,096 | 7.90% | Meta Dominant |
| 6 | Riki | Agility | 53.83% | 366,094 | 11.71% | Meta Dominant |
| 7 | Dazzle | Universal | 53.18% | 285,474 | 9.13% | Meta Dominant |
| 8 | Shadow Shaman | Intelligence | 52.98% | 445,288 | 14.25% | Meta Dominant |
| 9 | Visage | Universal | 52.97% | 54,429 | 1.74% | Hidden Gem / Specialist |
| 10 | Silencer | Intelligence | 52.84% | 354,998 | 11.36% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 812,958 | 26.01% | 49.38% |
| 2 | Lion | 662,076 | 21.18% | 49.22% |
| 3 | Windranger | 526,168 | 16.83% | 49.99% |
| 4 | Rubick | 525,679 | 16.82% | 48.62% |
| 5 | Axe | 486,350 | 15.56% | 49.82% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Lion | 49.23% | 0.0807% | 628,945 |
| 2 | Ancient Apparition | 52.77% | 0.0938% | 332,511 |
| 3 | Sniper | 50.77% | 0.0942% | 623,555 |
| 4 | Pudge | 49.38% | 0.0955% | 772,739 |
| 5 | Drow Ranger | 48.76% | 0.1023% | 373,204 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.65% | 6.53% | 4,695,324 |
| Agility | 34 | 49.61% | 8.29% | 8,809,283 |
| Intelligence | 34 | 49.54% | 8.24% | 8,755,049 |
| Strength | 36 | 49.48% | 8.00% | 8,999,213 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.06% | 8.27% | 9,828,660 |
| Disabler | 3 | 49.98% | 12.39% | 1,161,998 |
| Carry | 66 | 49.48% | 7.88% | 16,262,917 |
| Initiator | 12 | 49.34% | 6.81% | 2,554,746 |
| Escape | 1 | 49.22% | 5.54% | 173,273 |
| Durable | 2 | 48.12% | 3.78% | 236,204 |
| Nuker | 5 | 47.73% | 6.66% | 1,041,071 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 8 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
