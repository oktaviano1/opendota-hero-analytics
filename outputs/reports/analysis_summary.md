# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-10`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `10` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 32,559,951 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,255,995 pertandingan
- **Rata-rata Win Rate:** 49.56% (Median: 49.74%, Std: 2.38%)
- **Rentang Win Rate:** 42.06% (Nature's Prophet) s.d. 55.44% (Abaddon)
- **Median Pick Rate:** 6.40% (Tertinggi: 25.97% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3079`, Spearman `rho = 0.3628` (Korelasi linear positif lemah (r=0.3079); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 37 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 19 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 27 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 845,458 | 25.97% | 49.36% | Popular Underperformer |
| 2 | Sniper | Agility | 682,745 | 20.97% | 50.80% | Meta Dominant |
| 3 | Lion | Intelligence | 678,142 | 20.83% | 49.28% | Popular Underperformer |
| 4 | Earthshaker | Strength | 586,792 | 18.02% | 50.81% | Meta Dominant |
| 5 | Monkey King | Agility | 580,477 | 17.83% | 50.94% | Meta Dominant |
| 6 | Windranger | Universal | 547,636 | 16.82% | 50.07% | Meta Dominant |
| 7 | Rubick | Intelligence | 540,661 | 16.61% | 48.71% | Popular Underperformer |
| 8 | Phantom Assassin | Agility | 532,536 | 16.36% | 50.38% | Meta Dominant |
| 9 | Axe | Strength | 506,461 | 15.55% | 49.74% | Popular Underperformer |
| 10 | Witch Doctor | Intelligence | 503,869 | 15.48% | 51.91% | Meta Dominant |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.44% | 392,247 | 12.05% | Meta Dominant |
| 2 | Spectre | Agility | 54.64% | 263,518 | 8.09% | Meta Dominant |
| 3 | Wraith King | Strength | 54.47% | 434,032 | 13.33% | Meta Dominant |
| 4 | Meepo | Universal | 54.40% | 76,521 | 2.35% | Hidden Gem / Specialist |
| 5 | Omniknight | Strength | 54.09% | 249,646 | 7.67% | Meta Dominant |
| 6 | Riki | Agility | 53.81% | 365,343 | 11.22% | Meta Dominant |
| 7 | Dazzle | Universal | 53.25% | 288,103 | 8.85% | Meta Dominant |
| 8 | Visage | Universal | 53.22% | 56,337 | 1.73% | Hidden Gem / Specialist |
| 9 | Shadow Shaman | Intelligence | 53.20% | 456,557 | 14.02% | Meta Dominant |
| 10 | Silencer | Intelligence | 52.96% | 366,275 | 11.25% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 845,458 | 25.97% | 49.36% |
| 2 | Lion | 678,142 | 20.83% | 49.28% |
| 3 | Rubick | 540,661 | 16.61% | 48.71% |
| 4 | Axe | 506,461 | 15.55% | 49.74% |
| 5 | Invoker | 496,679 | 15.25% | 49.50% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Lion | 49.22% | 0.0786% | 634,735 |
| 2 | Weaver | 50.34% | 0.0817% | 245,475 |
| 3 | Phantom Lancer | 51.43% | 0.0938% | 302,100 |
| 4 | Faceless Void | 50.75% | 0.0939% | 291,285 |
| 5 | Juggernaut | 50.02% | 0.1027% | 421,028 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.69% | 6.45% | 4,833,336 |
| Agility | 34 | 49.64% | 8.27% | 9,160,584 |
| Strength | 36 | 49.49% | 8.00% | 9,371,753 |
| Intelligence | 35 | 49.46% | 8.07% | 9,194,278 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 39 | 49.98% | 8.09% | 10,266,983 |
| Disabler | 3 | 49.98% | 12.30% | 1,201,931 |
| Carry | 66 | 49.50% | 7.89% | 16,952,951 |
| Initiator | 12 | 49.42% | 6.74% | 2,633,893 |
| Escape | 1 | 49.21% | 5.40% | 175,819 |
| Durable | 2 | 48.02% | 3.91% | 254,323 |
| Nuker | 5 | 47.76% | 6.60% | 1,074,051 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 10 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
