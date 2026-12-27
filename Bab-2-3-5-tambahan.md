# Draf tambahan Bab 2, 3, dan 5 (untuk direview)

Sisipkan di akhir bab masing-masing. Semua kasus dan angka contoh bersifat ilustratif, bukan data penelitian.

## Bab 2 (tambahan)

### 2.6 Tiga kasus untuk didiskusikan

**Kasus 1: ganti label.** Seorang mahasiswa mengganti nama organisasi, warna, dan status pada template Antrian, lalu menulis "kami mengembangkan sistem antrean". Masalahnya, kerangka program diaku sebagai karya sendiri. Perbaikan: sebut pekerjaan itu sebagai konfigurasi, lalu tentukan pertanyaan yang dijawab lewat pengujian.

**Kasus 2: dua naskah kembar.** Evaluasi yang sama dijalankan pada template Laundry dan Bengkel, lalu ditulis sebagai dua artikel dengan metode dan pembahasan hampir identik. Perbaikan: gabungkan sebagai studi dua kasus, kecuali keduanya menjawab pertanyaan yang berbeda.

**Kasus 3: pembimbing sebagai pencipta.** Mahasiswa merasa sungkan melaporkan bahwa pengguna gagal menyelesaikan tugas. Perbaikan: sepakati sejak proposal bahwa hasil negatif wajib dilaporkan, dan catat kesepakatan itu.

### 2.7 Catatan peran

Isi sejak awal penelitian, lalu perbarui menjelang pengiriman.

| Peran (CRediT) | Nama | Bukti kerja |
| --- | --- | --- |
| Conceptualization | | |
| Software | | |
| Investigation | | |
| Formal analysis | | |
| Writing – original draft | | |
| Supervision | | |

### 2.8 Latihan

Pilih satu kasus pada 2.6. Tulis pernyataan konflik kepentingan yang sesuai, lalu periksa apakah setiap kalimatnya benar-benar dapat dibuktikan.

## Bab 3 (tambahan)

### 3.6 Alur dari rilis ke sitasi

1. Bekukan artefak yang akan diuji, termasuk salinan kit.
2. Beri tag rilis dan catat hash commit.
3. Buat checksum.
4. Arsipkan pada repositori yang memberi pengenal persisten, sepanjang lisensi mengizinkan.
5. Cantumkan DOI versi di metode dan daftar pustaka.
6. Jika artefak berubah setelah uji, buat versi baru. Jangan mengganti isi versi lama.

### 3.7 Lemah dan lebih kuat

| Lemah | Lebih kuat |
| --- | --- |
| "Aplikasi dapat diakses di app.donat.id." | Nama artefak, versi, pengenal atau hash commit, dan tanggal akses |
| "Menggunakan DonatJS versi terbaru." | Versi atau tag yang benar-benar diuji |
| Tangkapan layar sebagai rujukan | Arsip kode yang dapat diperiksa |

Jika DOI belum ada, jangan menulis nomor sementara yang tampak seperti DOI. Gunakan tag, hash commit, dan URL repositori.

### 3.8 Latihan

Buat satu entri sitasi untuk artefak yang Anda pakai. Minta rekan menemukan versi yang sama hanya dari entri tersebut.

## Bab 5 (tambahan)

### 5.6 Memilih metode

| Jenis pertanyaan | Metode yang sesuai | Keluaran |
| --- | --- | --- |
| Dapatkah pengguna menyelesaikan tugas? | Uji kebergunaan | Tingkat keberhasilan, daftar hambatan |
| Apakah lebih cepat dari cara lama? | Eksperimen within-subject | Selisih waktu dan interval kepercayaan |
| Mengapa dipakai atau ditinggalkan? | Studi kasus, wawancara | Tema dan penjelasan kontekstual |
| Seberapa ringan aplikasinya? | Pengukuran kinerja berulang | Median dan sebaran |
| Adakah celah tertentu? | Uji terhadap model ancaman | Temuan per vektor |

### 5.7 Contoh hitung SUS

Jawaban satu partisipan untuk butir 1 sampai 10: 4, 2, 5, 1, 4, 2, 4, 2, 5, 1.

- Butir ganjil (4, 5, 4, 4, 5), masing-masing dikurangi 1: 3 + 4 + 3 + 3 + 4 = 17.
- Butir genap (2, 1, 2, 2, 1), dihitung 5 dikurangi jawaban: 3 + 4 + 3 + 3 + 4 = 17.
- Skor: (17 + 17) × 2,5 = **85**.

Hitung skor setiap partisipan lebih dulu, baru ringkas seluruhnya.

### 5.8 Sebelum mengambil data

- Lakukan uji coba kecil untuk menemukan instruksi yang membingungkan.
- Tetapkan definisi "kesalahan" dan "tugas selesai".
- Tentukan perlakuan untuk data hilang dan partisipan yang berhenti.
- Jangan gabungkan data uji coba dengan data utama.

### 5.9 Latihan

Ubah dua jawaban pada contoh 5.7, hitung ulang skornya, lalu jelaskan mengapa hasilnya bukan persentase.
