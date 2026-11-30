# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-11-30`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `1` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 35,151,842 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,515,184 pertandingan
- **Rata-rata Win Rate:** 49.53% (Median: 49.60%, Std: 2.37%)
- **Rentang Win Rate:** 41.88% (Nature's Prophet) s.d. 54.77% (Abaddon)
- **Median Pick Rate:** 6.47% (Tertinggi: 27.04% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3080`, Spearman `rho = 0.3538` (Korelasi linear positif lemah (r=0.3080); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 35 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 29 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 950,653 | 27.04% | 49.02% | Popular Underperformer |
| 2 | Lion | Intelligence | 791,540 | 22.52% | 48.99% | Popular Underperformer |
| 3 | Sniper | Agility | 730,862 | 20.79% | 50.61% | Meta Dominant |
| 4 | Phantom Assassin | Agility | 706,302 | 20.09% | 51.16% | Meta Dominant |
| 5 | Earthshaker | Strength | 695,266 | 19.78% | 50.89% | Meta Dominant |
| 6 | Rubick | Intelligence | 652,019 | 18.55% | 48.80% | Popular Underperformer |
| 7 | Invoker | Intelligence | 585,473 | 16.66% | 49.34% | Popular Underperformer |
| 8 | Witch Doctor | Intelligence | 584,499 | 16.63% | 51.51% | Meta Dominant |
| 9 | Windranger | Universal | 571,524 | 16.26% | 49.84% | Popular Underperformer |
| 10 | Riki | Agility | 550,884 | 15.67% | 54.18% | Meta Dominant |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 54.77% | 534,201 | 15.20% | Meta Dominant |
| 2 | Wraith King | Strength | 54.63% | 464,804 | 13.22% | Meta Dominant |
| 3 | Meepo | Universal | 54.20% | 92,587 | 2.63% | Hidden Gem / Specialist |
| 4 | Omniknight | Strength | 54.18% | 233,148 | 6.63% | Meta Dominant |
| 5 | Riki | Agility | 54.18% | 550,884 | 15.67% | Meta Dominant |
| 6 | Spectre | Agility | 54.15% | 285,943 | 8.13% | Meta Dominant |
| 7 | Troll Warlord | Agility | 53.63% | 173,598 | 4.94% | Hidden Gem / Specialist |
| 8 | Dazzle | Universal | 53.38% | 371,176 | 10.56% | Meta Dominant |
| 9 | Vengeful Spirit | Agility | 52.98% | 300,907 | 8.56% | Meta Dominant |
| 10 | Grimstroke | Intelligence | 52.96% | 304,176 | 8.65% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 950,653 | 27.04% | 49.02% |
| 2 | Lion | 791,540 | 22.52% | 48.99% |
| 3 | Rubick | 652,019 | 18.55% | 48.80% |
| 4 | Invoker | 585,473 | 16.66% | 49.34% |
| 5 | Windranger | 571,524 | 16.26% | 49.84% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Jakiro | 49.63% | 0.0710% | 260,163 |
| 2 | Primal Beast | 49.66% | 0.1020% | 225,679 |
| 3 | Crystal Maiden | 52.50% | 0.1059% | 494,770 |
| 4 | Pudge | 49.02% | 0.1061% | 925,983 |
| 5 | Necrophos | 47.63% | 0.1137% | 380,568 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.70% | 6.75% | 5,458,255 |
| Intelligence | 34 | 49.54% | 8.39% | 10,032,520 |
| Agility | 34 | 49.50% | 8.18% | 9,778,338 |
| Strength | 36 | 49.45% | 7.81% | 9,882,729 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.13% | 8.54% | 11,407,500 |
| Disabler | 3 | 49.82% | 12.99% | 1,370,134 |
| Initiator | 12 | 49.59% | 6.56% | 2,766,608 |
| Carry | 66 | 49.36% | 7.75% | 17,985,965 |
| Escape | 1 | 48.98% | 5.78% | 203,173 |
| Durable | 2 | 47.98% | 2.88% | 202,311 |
| Nuker | 5 | 47.65% | 6.92% | 1,216,151 |

## 9. Catatan Metodologis Dinamika Meta

Saat laporan disusun, Data Warehouse telah memuat 1 titik tanggal snapshot hasil koleksi sendiri (2026-11-30 pada Patch 7.42). Oleh karena itu, perubahan meta lintas-patch jangka panjang BELUM dapat disimpulkan dari snapshot mandiri saja. Sebagai pelengkap yang sah secara metodologis, analisis dinamika jangka pendek memanfaatkan deret harian 6 hari penuh asli dari endpoint /heroStats (pub_pick_trend & pub_win_trend), sedangkan akumulasi snapshot lintas-hari dan lintas-patch dirancang terbentuk otomatis melalui jadwal harian GitHub Actions.
