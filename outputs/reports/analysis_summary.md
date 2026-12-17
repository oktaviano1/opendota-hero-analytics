# Ringkasan Analisis Kinerja Hero dan Dinamika Meta Dota 2

**Tanggal Snapshot Terbaru:** `2026-12-17`  
**Patch Aktif:** `7.42` (rilis `2026-11-18`)  
**Jumlah Snapshot Tersimpan di Data Warehouse:** `17` tanggal snapshot

## 1. Gambaran Umum KPI

- **Total Hero Dianalisis:** 128 hero
- **Total Pick Publik (Jendela 7-Hari API):** 28,042,437 pick
- **Estimasi Total Pertandingan Publik (5v5):** 2,804,244 pertandingan
- **Rata-rata Win Rate:** 49.62% (Median: 49.74%, Std: 2.34%)
- **Rentang Win Rate:** 42.24% (Nature's Prophet) s.d. 55.83% (Abaddon)
- **Median Pick Rate:** 6.67% (Tertinggi: 46.78% pada Bex)
- **Korelasi Popularitas vs Efektivitas:** Pearson `r = 0.2222`, Spearman `rho = 0.3411` (Korelasi linear positif lemah (r=0.2222); popularitas pemilihan hero tidak otomatis menjamin tingkat kemenangan tinggi.)

## 2. Distribusi 4 Kuadran Meta (Popularitas vs Efektivitas)

- **Meta Dominant** (Pick Rate >= Median & Win Rate >= 50%): 38 hero
- **Hidden Gem / Specialist** (Pick Rate < Median & Win Rate >= 50%): 18 hero
- **Popular Underperformer** (Pick Rate >= Median & Win Rate < 50%): 26 hero
- **Niche / Out-of-Meta** (Pick Rate < Median & Win Rate < 50%): 46 hero

## 3. Top 10 Hero Berdasarkan Pick Count

| No | Hero | Atribut | Pick Count | Pick Rate | Win Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Bex | Intelligence | 1,311,960 | 46.78% | 49.12% | Popular Underperformer |
| 2 | Pudge | Strength | 732,437 | 26.12% | 49.37% | Popular Underperformer |
| 3 | Sniper | Agility | 566,781 | 20.21% | 50.32% | Meta Dominant |
| 4 | Lion | Intelligence | 559,541 | 19.95% | 49.46% | Popular Underperformer |
| 5 | Earthshaker | Strength | 485,443 | 17.31% | 50.91% | Meta Dominant |
| 6 | Monkey King | Agility | 470,203 | 16.77% | 50.96% | Meta Dominant |
| 7 | Windranger | Universal | 460,353 | 16.42% | 50.63% | Meta Dominant |
| 8 | Phantom Assassin | Agility | 449,142 | 16.02% | 50.91% | Meta Dominant |
| 9 | Rubick | Intelligence | 442,750 | 15.79% | 48.17% | Popular Underperformer |
| 10 | Invoker | Intelligence | 419,563 | 14.96% | 49.26% | Popular Underperformer |

## 4. Top 10 Hero Berdasarkan Win Rate

| No | Hero | Atribut | Win Rate | Pick Count | Pick Rate | Kuadran Meta |
|---:|---|---|---:|---:|---:|---|
| 1 | Abaddon | Universal | 55.83% | 299,470 | 10.68% | Meta Dominant |
| 2 | Wraith King | Strength | 54.50% | 364,459 | 13.00% | Meta Dominant |
| 3 | Omniknight | Strength | 54.27% | 187,863 | 6.70% | Meta Dominant |
| 4 | Riki | Agility | 54.21% | 282,737 | 10.08% | Meta Dominant |
| 5 | Spectre | Agility | 53.80% | 223,765 | 7.98% | Meta Dominant |
| 6 | Dazzle | Universal | 53.42% | 222,476 | 7.93% | Meta Dominant |
| 7 | Shadow Shaman | Intelligence | 53.37% | 385,315 | 13.74% | Meta Dominant |
| 8 | Silencer | Intelligence | 53.03% | 302,909 | 10.80% | Meta Dominant |
| 9 | Meepo | Universal | 53.03% | 64,587 | 2.30% | Hidden Gem / Specialist |
| 10 | Nyx Assassin | Universal | 53.01% | 194,255 | 6.93% | Meta Dominant |

## 5. Top 5 Hero Populer Tetapi Kurang Efektif (*Popular Underperformers*)

| No | Hero | Pick Count | Pick Rate | Win Rate |
|---:|---|---:|---:|---:|
| 1 | Bex | 1,311,960 | 46.78% | 49.12% |
| 2 | Pudge | 732,437 | 26.12% | 49.37% |
| 3 | Lion | 559,541 | 19.95% | 49.46% |
| 4 | Rubick | 442,750 | 15.79% | 48.17% |
| 5 | Invoker | 419,563 | 14.96% | 49.26% |

## 6. Top 5 Hero dengan Performa Paling Stabil (6 Hari Penuh Terakhir)

| No | Hero | Rata-rata Daily WR | Std Dev Daily WR | Total 6-Hari Pick |
|---:|---|---:|---:|---:|
| 1 | Invoker | 49.26% | 0.0935% | 408,066 |
| 2 | Earthshaker | 50.91% | 0.1209% | 473,586 |
| 3 | Undying | 49.83% | 0.1288% | 241,938 |
| 4 | Dragon Knight | 50.11% | 0.1355% | 250,422 |
| 5 | Bristleback | 50.04% | 0.1449% | 240,673 |

## 7. Perbandingan Berdasarkan Atribut Primer

| Atribut Primer | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Universal | 23 | 49.78% | 6.14% | 3,957,666 |
| Strength | 36 | 49.62% | 7.65% | 7,722,643 |
| Intelligence | 35 | 49.59% | 8.85% | 8,686,626 |
| Agility | 34 | 49.54% | 8.05% | 7,675,502 |

## 8. Perbandingan Berdasarkan Peran Utama (*Primary Role*)

| Peran Utama | Jumlah Hero | Rata-rata Win Rate | Rata-rata Pick Rate | Total Pick |
|---|---:|---:|---:|---:|
| Disabler | 3 | 50.22% | 12.09% | 1,017,151 |
| Support | 39 | 50.06% | 8.67% | 9,486,271 |
| Initiator | 12 | 49.63% | 6.35% | 2,138,009 |
| Carry | 66 | 49.54% | 7.69% | 14,238,998 |
| Escape | 1 | 49.10% | 4.70% | 131,892 |
| Durable | 2 | 47.98% | 3.56% | 199,544 |
| Nuker | 5 | 47.57% | 5.92% | 830,572 |

## 9. Catatan Metodologis Dinamika Meta

Data Warehouse telah mengumpulkan 17 titik tanggal snapshot mandiri beserta deret harian 7-hari bawaan API, memungkinkan pembandingan lintas-tanggal.
