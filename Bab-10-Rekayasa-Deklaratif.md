## Bab 10. Rekayasa Aplikasi Deklaratif: Bedah DonatJS Kit

Setelah membaca bab ini, pembaca diharapkan dapat (1) menjelaskan pemisahan data, konfigurasi, dan mesin, (2) merancang aplikasi kecil secara deklaratif, dan (3) menurunkan pertanyaan penelitian dari keputusan rancangan.

Uraian bab ini berdasarkan dokumentasi artefak A2 (Lampiran E). Perilaku yang diuraikan belum diverifikasi ulang melalui pengujian untuk buku ini.

### 10.1 Gagasan dasar

Pengembang aplikasi hanya menulis tiga berkas: `index.html`, `config.js`, dan berkas data. Tampilan dan perilaku berada di kit bersama. `config.js` hanya berisi data, tanpa fungsi. Akibatnya, sebagian besar perbedaan antaraplikasi dapat dibaca sebagai perbedaan deklarasi.

| Lapisan | Isi | Pemilik perubahan |
| --- | --- | --- |
| Data | Tabel, tipe kolom, contoh rekaman | Pengembang aplikasi |
| Konfigurasi | Halaman, hitungan, dokumen, laporan, menu | Pengembang aplikasi |
| Mesin | Daftar, formulir, rute, cetak, grafik | Pemelihara kit |

Pemisahan ini merupakan bentuk penggunaan ulang perangkat lunak (Krueger, 1992). Kebutuhan yang tidak dapat dinyatakan lewat konfigurasi diselesaikan dengan memperluas kit.

### 10.2 Skema data ringkas

```js
var dataset = {
  kategori: _T("kode|nama|status:option:Aktif,Nonaktif",
               [["K01", "Makanan", "Aktif"]]),
  produk: _T("kode|nama|kategori_id:ref:kategori|stok:number|harga:rp",
             [ /* baris contoh */ ])
};
```

Setiap kolom ditulis sebagai nama, tipe, dan argumen. Tipe yang tersedia meliputi teks, area teks, angka, rupiah, tanggal, pilihan, dan acuan ke tabel lain. Dari satu deklarasi ini mesin dapat menurunkan kolom daftar, filter, formulir, dan pencarian.

### 10.3 Hitungan tanpa kode

Kolom hitung dinyatakan dengan empat rumus: perkalian, pengurangan, penjumlahan baris anak, dan banyaknya baris anak. Contohnya, total penjualan adalah jumlah subtotal pada tabel rincian.

Batas ekspresi ini disengaja. Konfigurasi tetap mudah diperiksa, tetapi aturan seperti pengurangan stok otomatis atau denda berdasarkan tanggal berada di luar lingkup kit.

### 10.4 Alur, dokumen, dan laporan

- Alur status ditulis sebagai urutan nilai, lalu mesin menyediakan tombol lanjut.
- Tabel anak tampil sebagai tab pada halaman rincian dan dapat bersarang.
- Dokumen cetak (nota, struk, kwitansi, surat) berasal dari satu definisi data.
- Laporan mengelompokkan menurut acuan, bulan, atau pilihan.

### 10.5 Kompatibilitas sebagai keputusan arsitektur

Semua aplikasi memuat kit yang sama, sehingga satu perubahan berdampak pada semuanya. Dokumentasi menetapkan aturan: perubahan harus kompatibel mundur, dan perubahan yang merusak diterbitkan pada jalur berversi. Ini memudahkan perbaikan massal, tetapi juga memperluas dampak kesalahan. Untuk penelitian, kunci salinan kit (Bab 3.2).

### 10.6 Antarmuka menurut lebar layar

Menu tampil sebagai sidebar pada layar lebar dan menjadi lima slot pada layar paling lebar 700 piksel. Menu aksi tabel tampil sebagai popover di desktop dan lembar bawah di ponsel. Dokumentasi mencatat rentang 451 sampai 700 piksel belum diuji.

### 10.7 Apa yang sudah dan belum diuji

| Sudah diuji di Chromium (menurut dokumentasi) | Belum diuji |
| --- | --- |
| Landing, dasbor, profil, daftar | Lebar 451–700 piksel |
| Rincian bertab, alur status, tambah item | Penyimpanan lokal penuh |
| Laporan, dokumen cetak di layar | Hasil PDF dari templat baru |
|  | Cetak di Firefox dan Safari |
|  | Opsi tema, hero, dan ikon kartu |

Daftar "belum diuji" adalah bahan penelitian yang siap dikerjakan.

### 10.8 Pertanyaan penelitian turunan

| Keputusan rancangan | Pertanyaan | Ukuran |
| --- | --- | --- |
| Konfigurasi tanpa fungsi | Apakah pemula lebih sedikit membuat kesalahan dibanding menulis kode antarmuka? | Jumlah galat, waktu tugas |
| Skema satu baris per tabel | Seberapa mudah skema dipahami pembaca baru? | Skor pemahaman |
| Kit bersama | Berapa aplikasi terdampak oleh satu perubahan yang merusak? | Uji regresi |
| Perluasan hanya di kit | Berapa persen kebutuhan domain tidak terpenuhi konfigurasi? | Analisis kesenjangan per kelompok katalog |

### 10.9 Latihan

Pilih satu proses peminjaman alat. Tulis tabelnya dengan notasi 10.2, tentukan satu kolom hitung dan satu alur status, lalu catat satu kebutuhan yang tidak dapat dinyatakan lewat konfigurasi.
