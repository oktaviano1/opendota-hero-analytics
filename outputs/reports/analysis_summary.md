# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-18`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `18` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 27,686,315 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,768,632 pertandingan
- **Rata-rata Win Rate:** 49.61% (Median: 49.73%, Std: 2.34%)
- **Rentang Win Rate:** 42.16% (Nature's Prophet) s.d. 55.90% (Abaddon)
- **Median Pick Rate:** 6.69% (Tertinggi: 43.70% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2363`, Spearman `rho = 0.3390` (Korelasi linear positif lemah (r=0.2363); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 39 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 17 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 25 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 47 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,209,764 | 43.70% | 49.57% | Popular Underperformer |
| 2 | Pudge | Strength | 721,989 | 26.08% | 49.26% | Popular Underperformer |
| 3 | Sniper | Agility | 560,103 | 20.23% | 50.25% | Meta Dominant |
| 4 | Lion | Intelligence | 552,818 | 19.97% | 49.41% | Popular Underperformer |
| 5 | Earthshaker | Strength | 479,672 | 17.33% | 50.92% | Meta Dominant |
| 6 | Monkey King | Agility | 462,340 | 16.70% | 51.01% | Meta Dominant |
| 7 | Windranger | Universal | 456,691 | 16.50% | 50.57% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 444,677 | 16.06% | 50.88% | Meta Dominant |
| 9 | Rubick | Intelligence | 435,815 | 15.74% | 48.08% | Popular Underperformer |
| 10 | Invoker | Intelligence | 416,664 | 15.05% | 49.18% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.90% | 295,431 | 10.67% | Meta Dominant |
| 2 | Wraith King | Strength | 54.45% | 362,041 | 13.08% | Meta Dominant |
| 3 | Omniknight | Strength | 54.31% | 186,725 | 6.74% | Meta Dominant |
| 4 | Riki | Agility | 54.11% | 276,036 | 9.97% | Meta Dominant |
| 5 | Spectre | Agility | 53.81% | 219,663 | 7.93% | Meta Dominant |
| 6 | Dazzle | Universal | 53.43% | 220,352 | 7.96% | Meta Dominant |
| 7 | Meepo | Universal | 53.36% | 64,653 | 2.34% | Hidden Gem / Specialist |
| 8 | Shadow Shaman | Intelligence | 53.27% | 381,509 | 13.78% | Meta Dominant |
| 9 | Silencer | Intelligence | 52.96% | 298,477 | 10.78% | Meta Dominant |
| 10 | Nyx Assassin | Universal | 52.95% | 192,872 | 6.97% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 1,209,764 | 43.70% | 49.57% |
| 2 | Pudge | 721,989 | 26.08% | 49.26% |
| 3 | Lion | 552,818 | 19.97% | 49.41% |
| 4 | Rubick | 435,815 | 15.74% | 48.08% |
| 5 | Invoker | 416,664 | 15.05% | 49.18% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Magnus | 49.94% | 0.1160% | 329,584 |
| 2 | Earthshaker | 50.91% | 0.1200% | 468,508 |
| 3 | Shadow Fiend | 47.30% | 0.1332% | 281,296 |
| 4 | Weaver | 50.89% | 0.1397% | 218,651 |
| 5 | Grimstroke | 52.47% | 0.1447% | 185,484 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.78% | 6.17% | 3,927,002 |
| Strength | 36 | 49.60% | 7.69% | 7,668,503 |
| Intelligence | 35 | 49.57% | 8.77% | 8,502,993 |
| Agility | 34 | 49.53% | 8.06% | 7,587,817 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.12% | 12.08% | 1,003,760 |
| Support | 39 | 50.05% | 8.60% | 9,289,235 |
| Initiator | 12 | 49.63% | 6.38% | 2,118,195 |
| Carry | 66 | 49.53% | 7.73% | 14,124,138 |
| Escape | 1 | 49.05% | 4.75% | 131,635 |
| Durable | 2 | 48.00% | 3.59% | 198,590 |
| Nuker | 5 | 47.53% | 5.93% | 820,762 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 18 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
