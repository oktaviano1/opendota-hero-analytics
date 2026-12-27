# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-27`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `27` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,709,369 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,870,937 pertandingan
- **Rata-rata Win Rate:** 50.11% (Median: 50.03%, Std: 2.37%)
- **Rentang Win Rate:** 43.11% (Nature's Prophet) s.d. 55.76% (Meepo)
- **Median Pick Rate:** 6.98% (Tertinggi: 29.95% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = -0.0742`, Spearman `rho = -0.1046` (Korelasi linear negatif sangat lemah (r=-0.0742); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 31 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 34 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 33 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 30 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 859,990 | 29.95% | 51.34% | Meta Dominant |
| 2 | Pudge | Strength | 736,380 | 25.65% | 49.10% | Popular Underperformer |
| 3 | Lion | Intelligence | 614,737 | 21.41% | 47.47% | Popular Underperformer |
| 4 | Sniper | Agility | 571,307 | 19.90% | 49.34% | Popular Underperformer |
| 5 | Earthshaker | Strength | 503,819 | 17.55% | 51.04% | Meta Dominant |
| 6 | Windranger | Universal | 486,453 | 16.94% | 50.67% | Meta Dominant |
| 7 | Rubick | Intelligence | 459,549 | 16.01% | 48.62% | Popular Underperformer |
| 8 | Ogre Magi | Strength | 456,608 | 15.90% | 47.21% | Popular Underperformer |
| 9 | Monkey King | Agility | 452,144 | 15.75% | 50.84% | Meta Dominant |
| 10 | Phantom Assassin | Agility | 443,322 | 15.44% | 49.90% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Meepo | Universal | 55.76% | 73,046 | 2.54% | Hidden Gem / Specialist |
| 2 | Visage | Universal | 55.31% | 56,293 | 1.96% | Hidden Gem / Specialist |
| 3 | Omniknight | Strength | 54.96% | 219,703 | 7.65% | Meta Dominant |
| 4 | Spectre | Agility | 54.49% | 232,110 | 8.08% | Meta Dominant |
| 5 | Lycan | Strength | 54.17% | 117,388 | 4.09% | Hidden Gem / Specialist |
| 6 | Riki | Agility | 54.17% | 264,802 | 9.22% | Meta Dominant |
| 7 | Wraith King | Strength | 53.83% | 372,121 | 12.96% | Meta Dominant |
| 8 | Dazzle | Universal | 53.67% | 229,039 | 7.98% | Meta Dominant |
| 9 | Elder Titan | Strength | 53.66% | 53,527 | 1.86% | Hidden Gem / Specialist |
| 10 | Chen | Intelligence | 53.61% | 44,600 | 1.55% | Hidden Gem / Specialist |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 736,380 | 25.65% | 49.10% |
| 2 | Lion | 614,737 | 21.41% | 47.47% |
| 3 | Sniper | 571,307 | 19.90% | 49.34% |
| 4 | Rubick | 459,549 | 16.01% | 48.62% |
| 5 | Ogre Magi | 456,608 | 15.90% | 47.21% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Shadow Fiend | 47.77% | 0.1456% | 296,577 |
| 2 | Shadow Shaman | 53.45% | 0.1644% | 389,917 |
| 3 | Weaver | 51.02% | 0.1859% | 235,812 |
| 4 | Pudge | 49.10% | 0.1952% | 711,188 |
| 5 | Magnus | 50.14% | 0.2559% | 342,145 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.66% | 6.52% | 4,304,733 |
| Intelligence | 35 | 50.24% | 8.49% | 8,526,463 |
| Agility | 34 | 49.89% | 8.04% | 7,849,442 |
| Strength | 36 | 49.85% | 7.77% | 8,028,731 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.69% | 6.54% | 2,254,817 |
| Disabler | 3 | 50.59% | 11.90% | 1,024,528 |
| Support | 39 | 50.47% | 8.49% | 9,507,253 |
| Carry | 66 | 49.95% | 7.78% | 14,741,291 |
| Escape | 1 | 49.80% | 4.82% | 138,456 |
| Nuker | 5 | 48.55% | 5.96% | 855,486 |
| Durable | 2 | 48.17% | 3.27% | 187,538 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 27 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
