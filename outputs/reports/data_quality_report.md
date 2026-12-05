# Laporan Kualitas Data (Sebelum dan Sesudah Cleaning)

**Waktu Ekstraksi (UTC):** `2026-12-05T08:56:16Z`  
**Tanggal Snapshot:** `2026-12-05`  
**Patch Aktif Terdeteksi:** `7.42` (rilis `2026-11-18`)

## 1. Ringkasan Perbandingan Kualitas Data

| Metrik Kualitas Data | Sebelum Cleaning (Raw API) | Sesudah Cleaning (Processed) |
|---|---:|---:|
| Jumlah Baris Hero | 127 | 127 |
| Jumlah Hero ID Unik | 127 | 127 |
| Jumlah Duplikasi Hero ID | 0 | 0 |
| Jumlah Kolom dengan Missing Values | 1 | 0 |
| Total Sel Missing (pada kolom terpilih) | 82 | 0 |
| Baris dengan `win_count > pick_count` | 0 | 0 |
| Baris dengan `pick_count < 0` atau `win_count < 0` | 0 | 0 |
| Baris dengan `pick_count == 0` (risiko bagi nol) | 0 | 0 |
| Jumlah Hero `8_pick == 0` (Immortal API limit) | 127 | *(didokumentasikan)* |

## 2. Rincian Missing Values pada Data Mentah API

| Nama Kolom (Raw JSON) | Jumlah Nilai Kosong (`null`) |
|---|---:|
| `turn_rate` | 82 |

## 3. Tindakan Data Cleaning dan Transformasi yang Diterapkan

- Menormalisasi nama hero (`localized_name`), pemetaan kode `primary_attr` (`str`/`agi`/`int`/`all`) ke label lengkap, serta penyeragaman format `roles` dipisahkan tanda `|`.
- Menangani nilai kosong (`null`) pada kolom `turn_rate` sebanyak 82 hero menggunakan imputasi median nilai non-null (`0.8`) tanpa menghapus baris hero.
- Memeriksa dan menghapus duplikasi `hero_id`: ditemukan 0 duplikat.
- Memvalidasi konsistensi numerik `win_count <= pick_count` (koreksi clamp: 0 baris) dan menghitung `loss_count = pick_count - win_count`.
- Menghitung `win_rate = (win_count / pick_count) * 100%` dengan proteksi pembagian nol (`pick_count == 0 -> 0.0`).
- Menghitung `pick_rate` berbasis estimasi total pertandingan 5v5 (`SUM(pub_pick) / 10 = 3,198,121.1` pertandingan), `effectiveness_score`, dan klasifikasi 4 kuadran `meta_quadrant` (median pick rate = `6.2852%`).
- Mencatat temuan keterbatasan sumber API: 127 dari 127 hero memiliki `8_pick = 0` pada bracket Immortal (dampak kebijakan privasi data pertandingan rank tinggi Valve), sehingga agregasi utama menggunakan `pub_pick` dan `pub_win`.
- Memisahkan tren harian 7-hari bawaan API (`hero_daily_trend.csv`) dari akumulasi snapshot historis koleksi sendiri (`hero_snapshot.csv`) dengan mekanisme deduplikasi `(snapshot_date, hero_id)`.
