# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-09`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `9` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 127 hero
- **Total Pick Publik (Jendela 7-Hari API):** 30,991,510 pick
- **Estimasi Total Pertandingan Publik (5v5):** 3,099,151 pertandingan
- **Rata-rata Win Rate:** 49.57% (Median: 49.74%, Std: 2.35%)
- **Rentang Win Rate:** 42.02% (Nature's Prophet) s.d. 55.40% (Abaddon)
- **Median Pick Rate:** 6.37% (Tertinggi: 25.94% pada Pudge)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.3024`, Spearman `rho = 0.3620` (Korelasi linear positif lemah (r=0.3024); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 37 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 27 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 45 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Pudge | Strength | 804,010 | 25.94% | 49.35% | Popular Underperformer |
| 2 | Sniper | Agility | 652,969 | 21.07% | 50.77% | Meta Dominant |
| 3 | Lion | Intelligence | 651,573 | 21.02% | 49.22% | Popular Underperformer |
| 4 | Earthshaker | Strength | 562,013 | 18.13% | 50.74% | Meta Dominant |
| 5 | Monkey King | Agility | 547,944 | 17.68% | 50.88% | Meta Dominant |
| 6 | Windranger | Universal | 524,095 | 16.91% | 49.97% | Popular Underperformer |
| 7 | Rubick | Intelligence | 514,715 | 16.61% | 48.64% | Popular Underperformer |
| 8 | Phantom Assassin | Agility | 509,685 | 16.45% | 50.35% | Meta Dominant |
| 9 | Witch Doctor | Intelligence | 484,668 | 15.64% | 51.83% | Meta Dominant |
| 10 | Axe | Strength | 481,810 | 15.55% | 49.80% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.40% | 381,267 | 12.30% | Meta Dominant |
| 2 | Spectre | Agility | 54.69% | 252,050 | 8.13% | Meta Dominant |
| 3 | Wraith King | Strength | 54.53% | 414,072 | 13.36% | Meta Dominant |
| 4 | Meepo | Universal | 54.47% | 72,774 | 2.35% | Hidden Gem / Specialist |
| 5 | Omniknight | Strength | 54.06% | 241,737 | 7.80% | Meta Dominant |
| 6 | Riki | Agility | 53.74% | 354,479 | 11.44% | Meta Dominant |
| 7 | Dazzle | Universal | 53.17% | 276,668 | 8.93% | Meta Dominant |
| 8 | Visage | Universal | 53.15% | 53,364 | 1.72% | Hidden Gem / Specialist |
| 9 | Shadow Shaman | Intelligence | 53.06% | 439,188 | 14.17% | Meta Dominant |
| 10 | Silencer | Intelligence | 52.90% | 350,569 | 11.31% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Pudge | 804,010 | 25.94% | 49.35% |
| 2 | Lion | 651,573 | 21.02% | 49.22% |
| 3 | Windranger | 524,095 | 16.91% | 49.97% |
| 4 | Rubick | 514,715 | 16.61% | 48.64% |
| 5 | Axe | 481,810 | 15.55% | 49.80% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Lion | 49.24% | 0.0718% | 615,308 |
| 2 | Phantom Lancer | 51.43% | 0.0843% | 293,856 |
| 3 | Weaver | 50.32% | 0.0939% | 238,296 |
| 4 | Sniper | 50.78% | 0.0959% | 615,035 |
| 5 | Pudge | 49.38% | 0.1045% | 759,560 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.67% | 6.50% | 4,634,864 |
| Agility | 34 | 49.63% | 8.30% | 8,745,795 |
| Intelligence | 34 | 49.55% | 8.23% | 8,668,401 |
| Strength | 36 | 49.47% | 8.02% | 8,942,450 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Support | 38 | 50.08% | 8.24% | 9,707,998 |
| Disabler | 3 | 49.96% | 12.35% | 1,148,478 |
| Carry | 66 | 49.49% | 7.91% | 16,171,951 |
| Initiator | 12 | 49.37% | 6.77% | 2,518,997 |
| Escape | 1 | 49.20% | 5.52% | 171,069 |
| Durable | 2 | 48.07% | 3.85% | 238,368 |
| Nuker | 5 | 47.76% | 6.68% | 1,034,649 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 9 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
