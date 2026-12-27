# Draf tambahan Bab 4, 6, dan 7 (untuk direview)

Sisipkan di akhir bab masing-masing. Seluruh contoh bersifat ilustratif, bukan hasil penelitian.

## Bab 4 (tambahan)

### 4.4 Satu masalah, tiga jenjang

Template yang sama dapat melahirkan penelitian dengan kedalaman berbeda. Contoh berikut memakai masalah antrean layanan.

| Jenjang | Pertanyaan penelitian | Bukti minimum | Kontribusi |
| --- | --- | --- | --- |
| S1 | Apakah petugas loket dapat menyelesaikan tugas antrean dengan aplikasi hasil adaptasi? | Uji tugas, tingkat keberhasilan, SUS | Adaptasi yang terdokumentasi dan teruji |
| S2 | Faktor apa yang membedakan penerimaan aplikasi antarjenis loket? | Instrumen tervalidasi atau baseline setara, analisis inferensial | Penjelasan tentang adopsi pada konteks tertentu |
| S3 | Prinsip rancangan apa yang membuat aplikasi berbasis konfigurasi dapat diadaptasi lintas domain tanpa mengubah kerangka? | Beberapa domain, iterasi rancangan, evaluasi pembanding | Prinsip atau model yang dapat diuji ulang |

Menambah jumlah template yang diuji tidak otomatis menaikkan jenjang. Yang menaikkan kedalaman adalah jenis pengetahuan yang dihasilkan.

### 4.5 Matriks keselarasan

Sebelum proposal diajukan, isi satu baris untuk setiap pertanyaan penelitian.

| Pertanyaan | Tujuan | Data | Instrumen | Analisis | Bentuk jawaban |
| --- | --- | --- | --- | --- | --- |
| RQ1: waktu rekap | Membandingkan dua cara | Durasi per partisipan | Lembar waktu | Uji berpasangan | Selisih dan interval kepercayaan |
| RQ2: kesalahan | Membandingkan dua cara | Jumlah kesalahan | Kunci jawaban | Uji berpasangan | Selisih dan ukuran efek |
| RQ3: kebergunaan | Menggambarkan persepsi | Jawaban 10 butir | SUS | Deskriptif | Median, rerata, simpangan baku |

Pertanyaan tanpa data berarti belum dapat dijawab. Data tanpa pertanyaan sebaiknya tidak dikumpulkan, apalagi jika menyangkut data pribadi.

### 4.6 Menulis kalimat kontribusi

Gunakan pola: untuk **siapa**, dalam **konteks** apa, penelitian menghasilkan **apa**, dibuktikan dengan **apa**.

- Lemah: "Penelitian ini membuat aplikasi antrean modern."
- Lebih kuat: "Penelitian ini mendokumentasikan adaptasi template Antrian untuk satu loket dan membandingkan waktu serta kesalahan rekapnya dengan pencatatan kertas."

Hindari kata "pertama", "baru", atau "unggul" tanpa penelusuran pustaka dan pembanding.

### 4.7 Latihan

Tulis satu gejala dari lingkungan Anda, naikkan sampai menjadi pertanyaan penelitian, lalu isi satu baris matriks keselarasan. Minta seorang rekan menunjukkan kata yang belum dapat diukur.

## Bab 6 (tambahan)

### 6.5 Kalimat yang berlebihan dan yang sesuai bukti

| Bagian | Berlebihan | Sesuai bukti |
| --- | --- | --- |
| Abstrak | "Sistem terintegrasi dan aman." | "Prototipe satu perangkat tanpa sinkronisasi data." |
| Metode | "Aplikasi dikembangkan dari awal." | "Aplikasi diadaptasi dari template Antrian; perubahan dirinci pada matriks." |
| Hasil | "Aplikasi terbukti efektif." | "Median waktu tugas adalah [nilai] detik." |
| Kesimpulan | "Dapat diterapkan di semua instansi." | "Temuan berlaku pada konteks uji; konteks lain perlu replikasi." |

### 6.6 Matriks klaim dan bukti

Daftar setiap klaim di abstrak dan kesimpulan, lalu tunjuk buktinya. Klaim tanpa bukti dihapus atau dipindahkan ke saran.

| Klaim | Bukti | Lokasi di naskah | Batas |
| --- | --- | --- | --- |
| Dapat dibuka offline setelah kunjungan pertama | Uji mode pesawat pada perangkat studi | [subbab] | Perangkat dan peramban yang diuji |
| Data CSV utuh setelah ekspor-impor | Skenario C1 sampai C7 (Bab 8.5) | [subbab] | Berkas uji yang dipakai |
| Mudah digunakan | Skor SUS dan uji tugas | [subbab] | Partisipan studi |

### 6.7 Membuat dan memeriksa checksum

Di Linux, dari folder paket replikasi:

```bash
find . -type f ! -name SHA256SUMS -exec sha256sum {} + > SHA256SUMS
sha256sum -c SHA256SUMS
```

Perintah pertama mencatat sidik setiap berkas. Perintah kedua memeriksa bahwa isinya tidak berubah. Di Windows PowerShell, sidik satu berkas dapat dihitung dengan `Get-FileHash namaberkas -Algorithm SHA256`.

Checksum membuktikan berkas sama dengan yang dicatat, bukan bahwa isinya benar atau aman.

### 6.8 Susunan folder yang disarankan

```text
replikasi/
  README.md
  CITATION.cff
  CHANGELOG.md
  LICENSE
  artefak/     tiga berkas template dan sw.js
  kit/         salinan kit yang diuji
  data/        data fiktif atau teranonimkan
  instrumen/   protokol tugas dan kuesioner
  analisis/    skrip analisis
  SHA256SUMS
```

### 6.9 Latihan

Ambil satu abstrak, garis bawahi setiap klaim, lalu isi matriks klaim dan bukti. Hitung berapa klaim yang harus dilemahkan.

## Bab 7 (tambahan)

### 7.1 Memilih topik dari katalog

Jangan mulai dari aplikasi yang paling menarik. Mulai dari empat pertanyaan:

1. Apakah ada pengguna nyata yang dapat diamati dan bersedia berpartisipasi?
2. Apakah masalahnya dapat diukur?
3. Apakah dapat diuji dengan data fiktif atau teranonimkan?
4. Apakah tujuan penelitian masih dapat dicapai dengan batas template?

Jika salah satu jawabannya tidak, ganti topik atau nyatakan pengembangan tambahan yang harus dibuat dan diuji.

### 7.2 Arah penelitian per kelompok

**Operasional harian dan jasa.** Bandingkan pencatatan lama dengan alur status pada aplikasi. Ukur waktu layanan dan tiket terlewat. Cocok untuk desain within-subject.

**Niaga dan perdagangan.** Uji rekonsiliasi: transaksi simulasi yang sama dicatat dengan dua cara, lalu dibandingkan dengan kunci jawaban. Jangan mengklaim pengelolaan stok otomatis.

**Keuangan.** Gunakan kasus akuntansi buatan dengan selisih yang sengaja ditanam. Ukur berapa yang ditemukan pengguna. Hasilnya bukan bukti kepatuhan akuntansi atau pajak.

**Pemesanan, jadwal, dan perjalanan.** Siapkan skenario jadwal bentrok dan amati apakah pengguna mendeteksinya. Deteksi otomatis hanya diklaim bila sudah diperiksa di kode dan diuji.

**Pendidikan dan riset.** Uji aksesibilitas dan waktu muat pada perangkat berspesifikasi rendah. Hindari ujian berisiko tinggi.

**Pemerintahan dan administrasi.** Ukur ketepatan petugas menelusuri status berkas simulasi. Integrasi antarinstansi berada di luar lingkup.

**Kesehatan, SDM, dan sosial.** Teliti pemahaman petugas tentang batas privasi dengan data fiktif. Wawancara dan studi kasus lebih tepat daripada uji pada data nyata.

**Aset, industri, dan lingkungan.** Bandingkan kelengkapan catatan pemeliharaan atau pemantauan manual. Perubahan kepatuhan jadwal memerlukan pengamatan yang cukup panjang.

**Komunikasi, konten, dan media.** Amati pemahaman tim kecil terhadap alur draf, tinjau, dan terbit. Jangan menilai keamanan hak akses dari tampilan menu.

**Pribadi, acara, dan utilitas.** Lakukan studi longitudinal tentang pemakaian berulang. Rencanakan cara mengumpulkan data pemakaian, karena data tersimpan di perangkat masing-masing.

**Teknologi dan pemantauan.** Evaluasi kelengkapan informasi pada prototipe dasbor berdata manual. Klaim pemantauan waktu nyata memerlukan pengembangan tambahan.

### 7.3 Latihan

Pilih dua template dari kelompok berbeda. Nilai keduanya dengan empat pertanyaan pada 7.1, lalu tulis alasan memilih salah satu.
