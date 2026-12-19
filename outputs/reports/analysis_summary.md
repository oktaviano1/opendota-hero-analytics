# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-19`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `19` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 27,110,027 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,711,003 pertandingan
- **Rata-rata Win Rate:** 49.60% (Median: 49.77%, Std: 2.35%)
- **Rentang Win Rate:** 42.16% (Nature's Prophet) s.d. 55.84% (Abaddon)
- **Median Pick Rate:** 6.71% (Tertinggi: 40.76% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2462`, Spearman `rho = 0.3367` (Korelasi linear positif lemah (r=0.2462); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,104,944 | 40.76% | 49.89% | Popular Underperformer |
| 2 | Pudge | Strength | 702,789 | 25.92% | 49.21% | Popular Underperformer |
| 3 | Sniper | Agility | 551,032 | 20.33% | 50.22% | Meta Dominant |
| 4 | Lion | Intelligence | 540,966 | 19.95% | 49.37% | Popular Underperformer |
| 5 | Earthshaker | Strength | 469,043 | 17.30% | 50.87% | Meta Dominant |
| 6 | Monkey King | Agility | 451,097 | 16.64% | 50.97% | Meta Dominant |
| 7 | Windranger | Universal | 448,106 | 16.53% | 50.50% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 437,495 | 16.14% | 50.89% | Meta Dominant |
| 9 | Rubick | Intelligence | 426,214 | 15.72% | 48.05% | Popular Underperformer |
| 10 | Axe | Strength | 410,744 | 15.15% | 49.81% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.84% | 287,182 | 10.59% | Meta Dominant |
| 2 | Wraith King | Strength | 54.35% | 358,146 | 13.21% | Meta Dominant |
| 3 | Omniknight | Strength | 54.33% | 184,179 | 6.79% | Meta Dominant |
| 4 | Riki | Agility | 54.09% | 267,300 | 9.86% | Meta Dominant |
| 5 | Spectre | Agility | 53.87% | 212,892 | 7.85% | Meta Dominant |
| 6 | Meepo | Universal | 53.60% | 64,783 | 2.39% | Hidden Gem / Specialist |
| 7 | Dazzle | Universal | 53.43% | 215,620 | 7.95% | Meta Dominant |
| 8 | Shadow Shaman | Intelligence | 53.31% | 373,604 | 13.78% | Meta Dominant |
| 9 | Silencer | Intelligence | 52.91% | 290,698 | 10.72% | Meta Dominant |
| 10 | Nyx Assassin | Universal | 52.87% | 189,194 | 6.98% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 1,104,944 | 40.76% | 49.89% |
| 2 | Pudge | 702,789 | 25.92% | 49.21% |
| 3 | Lion | 540,966 | 19.95% | 49.37% |
| 4 | Rubick | 426,214 | 15.72% | 48.05% |
| 5 | Axe | 410,744 | 15.15% | 49.81% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Anti-Mage | 48.05% | 0.0913% | 340,351 |
| 2 | Earthshaker | 50.87% | 0.0925% | 457,010 |
| 3 | Shadow Fiend | 47.32% | 0.1386% | 276,177 |
| 4 | Lion | 49.38% | 0.1407% | 525,735 |
| 5 | Zeus | 49.13% | 0.1417% | 299,033 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.76% | 6.19% | 3,858,502 |
| Strength | 36 | 49.61% | 7.76% | 7,571,471 |
| Intelligence | 35 | 49.56% | 8.68% | 8,239,761 |
| Agility | 34 | 49.52% | 8.07% | 7,440,293 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.07% | 12.03% | 978,447 |
| Support | 39 | 50.03% | 8.52% | 9,003,679 |
| Initiator | 12 | 49.64% | 6.41% | 2,085,889 |
| Carry | 66 | 49.53% | 7.77% | 13,910,458 |
| Escape | 1 | 48.92% | 4.75% | 128,736 |
| Durable | 2 | 48.07% | 3.67% | 198,987 |
| Nuker | 5 | 47.53% | 5.93% | 803,831 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 19 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
