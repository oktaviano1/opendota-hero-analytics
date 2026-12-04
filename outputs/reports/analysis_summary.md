# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-04`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `4` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 32,761,321 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,276,132 pertandingan
- **Rata-rata Win Rate:** 49.55% (Median: 49.73%, Std: 2.34%)
- **Rentang Win Rate:** 42.09% (Nature's Prophet) s.d. 54.86% (Abaddon)
- **Median Pick Rate:** 6.30% (Tertinggi: 26.54% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3065`, Spearman `rho = 0.3557` (Korelasi linear positif lemah (r=0.3065); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 36 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 17 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 28 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 869,615 | 26.54% | 49.20% | Popular Underperformer |
| 2 | Lion | Intelligence | 721,594 | 22.03% | 48.96% | Popular Underperformer |
| 3 | Sniper | Agility | 699,023 | 21.34% | 50.72% | Meta Dominant |
| 4 | Earthshaker | Strength | 634,640 | 19.37% | 50.53% | Meta Dominant |
| 5 | Rubick | Intelligence | 591,487 | 18.05% | 48.67% | Popular Underperformer |
| 6 | Phantom Assassin | Agility | 589,633 | 18.00% | 50.59% | Meta Dominant |
| 7 | Windranger | Universal | 545,109 | 16.64% | 49.90% | Popular Underperformer |
| 8 | Witch Doctor | Intelligence | 543,478 | 16.59% | 51.65% | Meta Dominant |
| 9 | Monkey King | Agility | 533,163 | 16.27% | 50.95% | Meta Dominant |
| 10 | Invoker | Intelligence | 530,286 | 16.19% | 49.39% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 54.86% | 460,585 | 14.06% | Meta Dominant |
| 2 | Wraith King | Strength | 54.50% | 438,348 | 13.38% | Meta Dominant |
| 3 | Spectre | Agility | 54.35% | 274,773 | 8.39% | Meta Dominant |
| 4 | Omniknight | Strength | 53.96% | 252,369 | 7.70% | Meta Dominant |
| 5 | Meepo | Universal | 53.82% | 79,670 | 2.43% | Hidden Gem / Specialist |
| 6 | Riki | Agility | 53.65% | 441,258 | 13.47% | Meta Dominant |
| 7 | Dazzle | Universal | 53.40% | 326,800 | 9.98% | Meta Dominant |
| 8 | Troll Warlord | Agility | 53.01% | 175,750 | 5.36% | Hidden Gem / Specialist |
| 9 | Lich | Intelligence | 52.92% | 338,286 | 10.33% | Meta Dominant |
| 10 | Vengeful Spirit | Agility | 52.86% | 301,160 | 9.19% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 869,615 | 26.54% | 49.20% |
| 2 | Lion | 721,594 | 22.03% | 48.96% |
| 3 | Rubick | 591,487 | 18.05% | 48.67% |
| 4 | Windranger | 545,109 | 16.64% | 49.90% |
| 5 | Invoker | 530,286 | 16.19% | 49.39% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Crystal Maiden | 52.42% | 0.0565% | 464,421 |
| 2 | Lifestealer | 50.19% | 0.0678% | 332,677 |
| 3 | Phantom Assassin | 50.59% | 0.0809% | 585,514 |
| 4 | Sniper | 50.72% | 0.0959% | 693,961 |
| 5 | Windranger | 49.91% | 0.1003% | 541,375 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.63% | 6.67% | 5,022,379 |
| Agility | 34 | 49.56% | 8.23% | 9,162,688 |
| Intelligence | 34 | 49.55% | 8.34% | 9,284,349 |
| Strength | 36 | 49.49% | 7.88% | 9,291,905 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.09% | 8.44% | 10,510,580 |
| Disabler | 3 | 49.92% | 12.70% | 1,248,187 |
| Carry | 66 | 49.44% | 7.78% | 16,819,525 |
| Escape | 1 | 49.39% | 5.67% | 185,798 |
| Initiator | 12 | 49.38% | 6.83% | 2,684,832 |
| Durable | 2 | 48.18% | 3.31% | 217,009 |
| Nuker | 5 | 47.64% | 6.69% | 1,095,390 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 4 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
