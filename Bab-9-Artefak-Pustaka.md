## Bab 9. Jejak Penelitian DonatJS: Membaca Bukti secara Kritis

Setelah membaca bab ini, pembaca diharapkan dapat (1) merangkum penelitian terbit yang berkaitan dengan DonatJS, (2) membedakan temuan dari klaim, dan (3) merancang penelitian lanjutan yang menutup celah bukti.

Penulis buku ini adalah pencipta DonatJS dan penulis studi yang dibahas. Bab ini karena itu merupakan telaah diri, bukan tinjauan independen.

### 9.1 Peta penelitian

| Studi | Fokus | Hubungan dengan DonatJS |
| --- | --- | --- |
| Sismadi dkk. (2025a) | Perbandingan DonatJS, Laravel, dan CodeIgniter pada sistem presensi wajah | Langsung: DonatJS diuji |
| Sismadi dkk. (2025b) | Aplikasi bank sampah berarsitektur microservice | Langsung: dibangun dengan DonatJS |
| Sismadi dkk. (2026) | Presensi wajah dengan WebAssembly dan microservices pada LMS | Tidak langsung: abstrak tidak menyebut DonatJS |

Studi ujian daring dengan framework KTUPAD (Sismadi dkk., 2021) mendahului rangkaian ini. KTUPAD adalah framework PHP, sehingga hasilnya tidak boleh dipakai sebagai bukti tentang DonatJS.

### 9.2 Perbandingan framework pada presensi wajah

Sismadi dkk. (2025a) mengukur tiga aplikasi dengan Google Lighthouse pada perangkat Intel Core i5 dengan RAM 8 GB, masing-masing tiga kali.

| Framework | FCP (ms) | LCP (ms) | TBT (ms) | CLS | Speed Index (ms) |
| --- | --- | --- | --- | --- | --- |
| DonatJS | 1200 | 2100 | 450 | 0,10 | 1800 |
| Laravel | 1300 | 2200 | 470 | 0,15 | 2000 |
| CodeIgniter | 1400 | 2300 | 490 | 0,18 | 2100 |

Studi yang sama melaporkan akurasi pengenalan wajah 92%, dengan penurunan pada pencahayaan kurang dan sudut yang tidak ideal, serta kesulitan mengintegrasikan OpenCV dengan DonatJS.

**Pembacaan kritis**

- Pada semua metrik di tabel, nilai lebih kecil berarti lebih baik. DonatJS memiliki TBT terendah dan CodeIgniter tertinggi. Pernyataan bahwa CodeIgniter lebih stabil pada beban berat tidak didukung oleh angka TBT tersebut.
- Selisih antar-framework kecil, hanya tiga kali pengukuran, dan sebaran tidak dilaporkan. Data ini belum cukup untuk menyimpulkan keunggulan.
- Ketiga nilai TBT berada di atas 200 ms, batas "baik" yang lazim dipakai Lighthouse.
- DonatJS bekerja di sisi klien, sedangkan Laravel dan CodeIgniter di sisi server. Kesetaraan fungsi dan kondisi pengujian perlu dijelaskan (lihat Bab 5.3).
- Akurasi 92% perlu disertai jumlah subjek, jumlah percobaan, dan ambang pencocokan.

### 9.3 Bank sampah digital

Sismadi dkk. (2025b) merancang aplikasi bank sampah dengan arsitektur microservice dan DonatJS melalui empat tahap Extreme Programming: perencanaan, perancangan, pengodean, dan pengujian. Penulis melaporkan FCP dan LCP lebih cepat, Speed Index lebih rendah, serta tata letak lebih stabil dibandingkan Laravel dan CodeIgniter.

Sebelum dipakai sebagai bukti, pembaca perlu memeriksa dari artikel lengkap: aplikasi pembandingnya, jumlah pengulangan, sebaran, dan kondisi jaringan.

### 9.4 Presensi dengan WebAssembly

Sismadi dkk. (2026) memakai Design Science Research. Deteksi dan ekstraksi fitur wajah berjalan di peramban dengan OpenCV.js (WebAssembly), sedangkan autentikasi, pencatatan, dan sesi ditangani layanan di server. Latensi presensi dilaporkan turun sekitar 72% dibandingkan pendekatan monolitik berbasis server, tanpa mengorbankan akurasi.

Studi ini menjawab sebagian kesulitan integrasi pada 9.2 di tingkat arsitektur. Temuannya tidak dapat diatribusikan kepada DonatJS tanpa bukti bahwa kit tersebut bagian dari artefak yang diuji.

### 9.5 Batas generalisasi

1. Studi 2025 terbit sebelum repositori donatjs-kit dibuat (November 2026). Hasilnya tidak boleh dianggap berlaku untuk kit dan 127 template saat ini.
2. Pencipta framework terlibat sebagai penulis pertama.
3. Replikasi oleh pihak independen belum ditelusuri secara sistematis.
4. Pengujian berfokus pada kinerja muat, bukan kebergunaan, keamanan, atau kemudahan pemeliharaan.

### 9.6 Agenda penelitian lanjutan

| Pertanyaan | Rancangan minimum | Perbaikan atas studi terdahulu |
| --- | --- | --- |
| Apakah kit saat ini lebih ringan daripada pustaka klien lain? | Aplikasi setara fungsi, minimal 30 pengukuran per kondisi | Baseline setara; median dan sebaran |
| Berapa biaya kunjungan pertama dan ulang? | Cache kosong dan terisi, jaringan dikunci | Memisahkan efek service worker |
| Apakah templatenya berguna bagi petugas? | Rancangan Bab 8 | Mengukur manusia, bukan hanya mesin |
| Dapatkah hasil direplikasi? | Peneliti lain memakai paket Bab 6.4 | Mengurangi bias pencipta |

Angka 30 adalah titik awal usulan. Tetapkan jumlah akhir dari variasi pada uji pendahuluan.

### 9.7 Latihan

Ambil tabel pada 9.2. Tulis dua kesimpulan yang didukung data dan dua yang tidak, beserta alasannya.

## Lampiran E. Daftar Artefak

Repositori dicantumkan sebagai **artefak**, bukan referensi, dan tidak masuk Daftar Pustaka. Semua beralamat di `github.com/sismadi/<nama>`. Daftar mencakup repositori publik yang cocok dengan kata "donat" per 27 Desember 2026. Isinya tidak seluruhnya diperiksa.

| Kode | Artefak | Peran | Commit (tanggal) |
| --- | --- | --- | --- |
| A1 | DonatJS | Framework MVC generasi awal | 24337b2 (3 Jul 2025) |
| A2 | donatjs-kit | Kit bersama | e44df62 (26 Des 2026) |
| A3 | donatjs-app | 127 template | c335a80 (26 Des 2026) |
| A4 | donatjs-sso | Portal SSO (demo) | 845d7e3 (26 Des 2026) |
| A5 | donatjs-ojs | Jurnal dan buku di Cloudflare Worker + D1 | belum dicatat |
| A6 | donatjs-learn | Aplikasi pembelajaran | belum dicatat |
| A7 | DonatJS-LMS | LMS | belum dicatat |
| A8 | donatjs-akademi | Aplikasi akademi | belum dicatat |
| A9 | donatjs-niaga | Penjualan dan akuntansi | belum dicatat |
| A10 | donatjs-shop | Toko daring | belum dicatat |
| A11 | DonatSVG | Pustaka manipulasi SVG | belum dicatat |
| A12 | donat | Repositori DonatJS | belum dicatat |
| A13 | donatjs-dev | Belum diperiksa | belum dicatat |
| A14 | donatjs-landing | Belum diperiksa | belum dicatat |
| A15 | site-donat-new | Belum diperiksa | belum dicatat |

Artefak dengan DOI (dari halaman profil dan README, belum diverifikasi ke arsipnya):

- DonatJS Kasir, Zenodo: 10.5281/zenodo.20319532
- OCW-PW, Figshare: 10.6084/m9.figshare.32400957

## Daftar Pustaka (tambahan)

Sismadi, W. (2024). *Pengembangan aplikasi web modern dengan DonatJS: Panduan lengkap menggunakan pola MVC*. P4I.

Sismadi, W., Darmawan, I., Wahyudi, W., & Nicolas, P. P. (2021). Implementasi pengembangan aplikasi ujian online menggunakan KTUPAD MVC framework. *Jurnal Ekonomi Manajemen Sistem Informasi, 2*(4), 433–446. https://doi.org/10.31933/jemsi.v2i4.437

Sismadi, W., Martono, B. A., Susanto, Y., & Muzaeni, A. (2025a). Perbandingan performa framework MVC dalam sistem kehadiran berbasis pengenalan wajah. *EDUTECH: Jurnal Inovasi Pendidikan Berbantuan Teknologi, 5*(1), 1–7. https://doi.org/10.51878/edutech.v5i1.4405

Sismadi, W., Martono, B. A., Hartini, E. F., & Putri, D. W. (2025b). Implementasi arsitektur microservice pada aplikasi bank sampah digital berbasis DonatJS. *Cendekia: Jurnal Ilmu Pengetahuan, 5*(4), 1874–1882. https://doi.org/10.51878/cendekia.v5i4.7140

Sismadi, W., Riadi, I., & Murinto. (2026). Penerapan presensi daring berbasis WebAssembly dan microservices untuk pengenalan wajah pada learning management system. *EDUTECH: Jurnal Inovasi Pendidikan Berbantuan Teknologi, 6*(2), 318–331. https://doi.org/10.51878/edutech.v6i2.9474
