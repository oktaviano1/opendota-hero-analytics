# PERENCANAAN PROYEK UTS
## Analisis Kinerja Hero dan Dinamika Meta pada Industri Gim Daring (Studi Kasus: OpenDota Public API)

**Institusi:** Politeknik Mardira Indonesia  
**Mata Kuliah:** Penambangan dan Pengolahan Data (Semester V)  
**Tahun Akademik:** 2026–2027  
**Dosen Pengampu:** Raden Deden Ahmad Hidayat, M.Kom.

---

## 1. Analisis Persyaratan Lembar Soal UTS

Berdasarkan lembar soal Ujian Tengah Semester (UTS) Ganjil Tahun Akademik 2026–2027, terdapat enam persyaratan inti yang wajib dibuktikan secara implementatif:

1. **Penentuan industri dan spesifikasi proses bisnis** yang berbeda dari contoh industri yang dibahas saat perkuliahan.
2. **Pembangunan Data Warehouse** menggunakan pemodelan dimensional (*Star Schema*).
3. **Sumber data non-OLTP**, yaitu menggunakan telemetri publik eksternal melalui *RESTful Public API* (OpenDota Public API), bukan basis data transaksional operasional internal.
4. **Otomatisasi dengan skrip Python**, berupa *pipeline* ETL modular yang dapat dijalankan ulang secara idempoten.
5. **Integrasi GitHub Actions**, sebagai orkestrator terjadwal (*cron*) dan pemicu manual (*workflow_dispatch*).
6. **Orisinalitas dan keunikan analitik**, diwujudkan melalui kerangka kerja **"Analisis Hubungan Popularitas dan Efektivitas Hero serta Pembentukan Data Historis melalui Pengumpulan Snapshot Berkala"**.

## 2. Identifikasi Industri dan Karakteristiknya

- **Industri:** Industri Gim Daring (*Online Gaming Industry*), khususnya segmen *Multiplayer Online Battle Arena* (MOBA) dan ekosistem *esports* kompetitif.
- **Objek Penelitian:** Dota 2 (dikembangkan oleh Valve Corporation).
- **Karakteristik Industri Gim Daring:**
  - Beroperasi sebagai *live-service game* yang terus berubah melalui pembaruan keseimbangan berkala (*balance patches*).
  - Menghasilkan volume data telemetri pertandingan yang sangat besar secara berkelanjutan dari jutaan pemain global.
  - Keseimbangan karakter (*hero balancing*) berdampak langsung terhadap pengalaman pemain (*player retention*), keragaman strategi (*draft diversity*), dan ekosistem turnamen *esports*.
  - Dinamika *metagame* (*meta*) bersifat cair: popularitas hero (*pick rate*) tidak selalu sejalan dengan efektivitas kemenangannya (*win rate*).

## 3. Spesifikasi Proses Bisnis

Proses bisnis utama yang dimodelkan adalah **Pemantauan Keseimbangan Permainan dan Analisis Metagame (*Game Balance & Metagame Analytics*)** pada tim *Game Balancing*, analis *esports*, dan *platform analytics*. Alur prosesnya mencakup:

1. **Pelepasan Patch (*Patch Deployment*):** Pengembang merilis penyesuaian statistik hero, item, dan peta (misalnya Patch 7.42).
2. **Akumulasi Telemetri Publik (*Match Telemetry Aggregation*):** Pertandingan daring menghasilkan catatan pemilihan (*pick*), kemenangan (*win*), kekalahan (*loss*), serta pemilihan/larangan turnamen profesional (*pro pick/ban*).
3. **Agregasi dan Pengambilan Snapshot Berkala:** Analis menarik ringkasan telemetri non-OLTP dari OpenDota Public API secara terjadwal untuk membentuk deret waktu historis lintas-hari dan lintas-patch.
4. **Evaluasi Keseimbangan Hero (*Balance Evaluation*):** Mengidentifikasi hero yang terlalu dominan (*overpowered*), populer namun kurang efektif (*popular underperformer*), maupun spesialis tersembunyi (*hidden gem*).
5. **Rekomendasi Penyesuaian (*Buff/Nerf & Draft Strategy*):** Hasil analisis menjadi dasar keputusan desain pembaruan patch berikutnya atau strategi *drafting* tim kompetitif.

## 4. Permasalahan Bisnis yang Diselesaikan Data Warehouse

- **Tidak tersedianya deret waktu lintas-patch secara langsung pada endpoint `/heroStats`:** Endpoint agregat hanya menyajikan statistik bergulir terkini (*recent rolling window*), sehingga analis tidak dapat melacak perubahan performa jangka panjang tanpa membangun penyimpanan historis sendiri.
- **Kebutuhan analisis multidimensi:** Data JSON mentah bersifat semi-terstruktur dan sulit diagregasi berdasarkan atribut hero, tipe serangan, peran (*role*), waktu snapshot, dan versi patch secara konsisten.
- **Risiko inkonsistensi dan duplikasi data:** Tanpa *pipeline* ETL yang tervalidasi dan mekanisme anti-duplikasi, pengumpulan berulang berpotensi merusak integritas perhitungan KPI.

## 5. Kebutuhan Data dan Indikator Kinerja Utama (KPI)

| No | KPI | Definisi / Rumus | Kegunaan Bisnis |
|---|---|---|---|
| 1 | **Pick Count** | Total pemilihan hero pada pertandingan publik (`pub_pick`) | Mengukur volume popularitas absolut hero |
| 2 | **Win Count & Loss Count** | `pub_win` dan `pub_pick - pub_win` | Mengukur jumlah kemenangan dan kekalahan aktual |
| 3 | **Win Rate (%)** | `(Win Count / Pick Count) × 100%` (aman terhadap pembagian nol) | Mengukur efektivitas kemenangan hero |
| 4 | **Pick Rate (%)** | `(Pick Count / Total Estimasi Pertandingan) × 100%`, di mana `Total Estimasi Pertandingan = SUM(pub_pick) / 10` | Mengukur probabilitas hero muncul dalam satu pertandingan 5v5 |
| 5 | **Effectiveness Score** | `(Win Rate - 50.0) × log10(Pick Count + 1)` | Mengukur dampak nyata hero terhadap meta (menghindari bias sampel kecil) |
| 6 | **Meta Quadrant** | Klasifikasi 4 kuadran berbasis median *Pick Rate* dan ambang *Win Rate* 50% | Memetakan relasi popularitas vs efektivitas (*Meta Dominant*, *Hidden Gem*, *Popular Underperformer*, *Niche/Out-of-Meta*) |
| 7 | **Daily Trend Delta** | Perubahan *daily win rate* dan *daily pick* pada jendela 7 hari asli API (`pub_pick_trend`, `pub_win_trend`) | Mendeteksi pergeseran jangka pendek dalam satu patch |

## 6. Strategi Teknologi

- **Sumber Data:** OpenDota Public API (`https://api.opendota.com/api/heroStats` dan `/api/constants/patch`).
- **Bahasa & Pustaka ETL:** Python 3.12 (`requests`, `pandas`, `numpy`, `sqlite3`, `matplotlib`, `seaborn`, `pytest`).
- **Data Warehouse:** SQLite 3 dengan *Star Schema* dan penegakan `PRAGMA foreign_keys = ON`.
- **Otomatisasi:** GitHub Actions (`.github/workflows/etl.yml`) dengan jadwal harian UTC yang dikonversi eksplisit ke WIB serta dukungan eksekusi manual `workflow_dispatch`.
