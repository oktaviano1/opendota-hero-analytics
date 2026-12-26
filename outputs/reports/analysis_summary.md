# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-26`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `26` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,390,961 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,839,096 pertandingan
- **Rata-rata Win Rate:** 49.99% (Median: 50.02%, Std: 2.26%)
- **Rentang Win Rate:** 42.78% (Nature's Prophet) s.d. 55.17% (Meepo)
- **Median Pick Rate:** 6.92% (Tertinggi: 30.88% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.0054`, Spearman `rho = -0.0056` (Korelasi linear positif sangat lemah (r=0.0054); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 32 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 32 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 32 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 32 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 876,694 | 30.88% | 51.20% | Meta Dominant |
| 2 | Pudge | Strength | 728,750 | 25.67% | 49.10% | Popular Underperformer |
| 3 | Lion | Intelligence | 598,951 | 21.10% | 47.88% | Popular Underperformer |
| 4 | Sniper | Agility | 568,780 | 20.03% | 49.50% | Popular Underperformer |
| 5 | Earthshaker | Strength | 496,967 | 17.50% | 50.98% | Meta Dominant |
| 6 | Windranger | Universal | 480,117 | 16.91% | 50.66% | Meta Dominant |
| 7 | Rubick | Intelligence | 454,005 | 15.99% | 48.54% | Popular Underperformer |
| 8 | Monkey King | Agility | 449,940 | 15.85% | 50.86% | Meta Dominant |
| 9 | Phantom Assassin | Agility | 444,435 | 15.65% | 50.15% | Meta Dominant |
| 10 | Ogre Magi | Strength | 440,483 | 15.51% | 47.99% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Meepo | Universal | 55.17% | 71,868 | 2.53% | Hidden Gem / Specialist |
| 2 | Omniknight | Strength | 54.84% | 214,384 | 7.55% | Meta Dominant |
| 3 | Visage | Universal | 54.55% | 54,307 | 1.91% | Hidden Gem / Specialist |
| 4 | Spectre | Agility | 54.41% | 228,259 | 8.04% | Meta Dominant |
| 5 | Riki | Agility | 54.14% | 264,545 | 9.32% | Meta Dominant |
| 6 | Wraith King | Strength | 53.96% | 370,591 | 13.05% | Meta Dominant |
| 7 | Lycan | Strength | 53.89% | 113,710 | 4.01% | Hidden Gem / Specialist |
| 8 | Dazzle | Universal | 53.51% | 225,653 | 7.95% | Meta Dominant |
| 9 | Shadow Shaman | Intelligence | 53.42% | 399,368 | 14.07% | Meta Dominant |
| 10 | Silencer | Intelligence | 53.34% | 305,958 | 10.78% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 728,750 | 25.67% | 49.10% |
| 2 | Lion | 598,951 | 21.10% | 47.88% |
| 3 | Sniper | 568,780 | 20.03% | 49.50% |
| 4 | Rubick | 454,005 | 15.99% | 48.54% |
| 5 | Ogre Magi | 440,483 | 15.51% | 47.99% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Crystal Maiden | 52.38% | 0.1831% | 352,501 |
| 2 | Pudge | 49.10% | 0.1929% | 704,295 |
| 3 | Shadow Shaman | 53.43% | 0.1948% | 384,255 |
| 4 | Shadow Fiend | 47.69% | 0.2223% | 292,495 |
| 5 | Weaver | 50.91% | 0.2390% | 232,772 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 50.43% | 6.46% | 4,215,376 |
| Intelligence | 35 | 50.07% | 8.49% | 8,441,108 |
| Strength | 36 | 49.82% | 7.78% | 7,955,616 |
| Agility | 34 | 49.80% | 8.06% | 7,778,861 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Initiator | 12 | 50.46% | 6.52% | 2,221,713 |
| Disabler | 3 | 50.42% | 11.89% | 1,013,040 |
| Support | 39 | 50.37% | 8.46% | 9,369,699 |
| Carry | 66 | 49.86% | 7.80% | 14,613,316 |
| Escape | 1 | 49.52% | 4.81% | 136,463 |
| Nuker | 5 | 48.28% | 5.96% | 846,257 |
| Durable | 2 | 48.21% | 3.35% | 190,473 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 26 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
