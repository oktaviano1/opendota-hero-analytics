# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-11`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `11` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 32,635,661 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,263,566 pertandingan
- **Rata-rata Win Rate:** 49.60% (Median: 49.71%, Std: 2.35%)
- **Rentang Win Rate:** 42.15% (Nature's Prophet) s.d. 55.54% (Abaddon)
- **Median Pick Rate:** 6.53% (Tertinggi: 25.97% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2848`, Spearman `rho = 0.3342` (Korelasi linear positif lemah (r=0.2848); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 847,456 | 25.97% | 49.42% | Popular Underperformer |
| 2 | Sniper | Agility | 683,328 | 20.94% | 50.74% | Meta Dominant |
| 3 | Lion | Intelligence | 672,976 | 20.62% | 49.33% | Popular Underperformer |
| 4 | Earthshaker | Strength | 581,093 | 17.81% | 50.87% | Meta Dominant |
| 5 | Monkey King | Agility | 578,631 | 17.73% | 50.92% | Meta Dominant |
| 6 | Windranger | Universal | 544,598 | 16.69% | 50.18% | Meta Dominant |
| 7 | Rubick | Intelligence | 538,983 | 16.52% | 48.63% | Popular Underperformer |
| 8 | Phantom Assassin | Agility | 531,183 | 16.28% | 50.43% | Meta Dominant |
| 9 | Axe | Strength | 506,100 | 15.51% | 49.69% | Popular Underperformer |
| 10 | Witch Doctor | Intelligence | 498,099 | 15.26% | 51.97% | Meta Dominant |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.54% | 383,599 | 11.75% | Meta Dominant |
| 2 | Spectre | Agility | 54.51% | 262,834 | 8.05% | Meta Dominant |
| 3 | Wraith King | Strength | 54.44% | 434,860 | 13.32% | Meta Dominant |
| 4 | Omniknight | Strength | 54.11% | 244,575 | 7.49% | Meta Dominant |
| 5 | Meepo | Universal | 54.07% | 75,477 | 2.31% | Hidden Gem / Specialist |
| 6 | Riki | Agility | 53.90% | 358,646 | 10.99% | Meta Dominant |
| 7 | Shadow Shaman | Intelligence | 53.36% | 452,777 | 13.87% | Meta Dominant |
| 8 | Dazzle | Universal | 53.29% | 281,840 | 8.64% | Meta Dominant |
| 9 | Visage | Universal | 53.20% | 55,765 | 1.71% | Hidden Gem / Specialist |
| 10 | Silencer | Intelligence | 53.03% | 365,072 | 11.19% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 847,456 | 25.97% | 49.42% |
| 2 | Lion | 672,976 | 20.62% | 49.33% |
| 3 | Rubick | 538,983 | 16.52% | 48.63% |
| 4 | Axe | 506,100 | 15.51% | 49.69% |
| 5 | Invoker | 492,904 | 15.10% | 49.49% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Drow Ranger | 48.71% | 0.0938% | 380,936 |
| 2 | Faceless Void | 50.74% | 0.0946% | 290,712 |
| 3 | Lich | 52.52% | 0.1182% | 296,057 |
| 4 | Zeus | 49.34% | 0.1188% | 370,337 |
| 5 | Dragon Knight | 50.36% | 0.1261% | 312,585 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.73% | 6.36% | 4,776,504 |
| Agility | 34 | 49.63% | 8.23% | 9,132,247 |
| Intelligence | 35 | 49.54% | 8.22% | 9,386,075 |
| Strength | 36 | 49.52% | 7.95% | 9,340,835 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 50.05% | 8.19% | 10,427,505 |
| Disabler | 3 | 50.05% | 12.23% | 1,197,147 |
| Carry | 66 | 49.52% | 7.85% | 16,914,875 |
| Initiator | 12 | 49.49% | 6.67% | 2,611,138 |
| Escape | 1 | 49.15% | 5.24% | 171,080 |
| Durable | 2 | 48.04% | 3.94% | 257,197 |
| Nuker | 5 | 47.79% | 6.48% | 1,056,719 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 11 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
