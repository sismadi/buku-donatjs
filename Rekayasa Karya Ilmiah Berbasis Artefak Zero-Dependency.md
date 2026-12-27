# Rekayasa Karya Ilmiah Berbasis Artefak Zero-Dependency

**Panduan Penulisan Akademik dengan 127 Template Aplikasi DonatJS**

Wawan Sismadi, S.Kom., M.Kom. · Naskah review, Desember 2026

## Halaman Judul

**REKAYASA KARYA ILMIAH BERBASIS ARTEFAK ZERO-DEPENDENCY**

Panduan Penulisan Akademik dengan 127 Template Aplikasi DonatJS

Untuk mahasiswa S1, S2, S3, dan dosen pembimbing

Wawan Sismadi, S.Kom., M.Kom.

&#91;NAMA PENERBIT\] · \[KOTA\] · 2027

## Halaman Hak Cipta

**Rekayasa Karya Ilmiah Berbasis Artefak Zero-Dependency: Panduan Penulisan Akademik dengan 127 Template Aplikasi DonatJS**

| Unsur | Keterangan |
| --- | --- |
| Penulis | Wawan Sismadi |
| Penyunting | \[NAMA PENYUNTING\] |
| Penata letak | \[NAMA\] |
| Desain sampul | \[NAMA\] |
| Penerbit | \[NAMA, ALAMAT, SUREL, SITUS PENERBIT\] |
| Cetakan | Pertama, \[BULAN\] 2027 |
| Ukuran dan tebal | \[UKURAN\] cm; \[JUMLAH\] halaman |
| ISBN | \[diisi setelah diterbitkan Perpusnas\] |

Hak cipta © 2027 Wawan Sismadi. Dilarang memperbanyak sebagian atau seluruh isi buku tanpa izin tertulis dari pemegang hak, kecuali untuk kutipan yang diizinkan peraturan perundang-undangan.

DonatJS adalah merek terdaftar atas nama PT Sismadi Langit Solusi (IDM001514641). Perlindungan merek tidak berarti pengesahan mutu teknis maupun ilmiah atas aplikasi yang dibahas.

## Kata Pengantar

Karya ilmiah di bidang rekayasa perangkat lunak dan sistem informasi sering terjebak pada dua kutub. Di satu sisi, waktu peneliti habis untuk merakit ulang formulir, tabel, dan laporan dasar. Di sisi lain, artefak yang dipakai ulang disajikan seolah-olah seluruhnya karya baru, tanpa keterlacakan versi, tanpa batas validitas, dan tanpa pengungkapan kepentingan.

Buku ini menawarkan jalan tengah. Template aplikasi DonatJS dipakai sebagai **artefak awal**, lalu peneliti diminta membuktikan dengan jujur apa yang ia tambahkan, apa yang ia uji, dan apa yang tidak dapat ia klaim. Gagasan dasarnya sederhana: penggunaan ulang itu sah, asalkan terlihat.

Pembaca yang dituju adalah mahasiswa penyusun skripsi, tesis, dan disertasi, dosen pembimbing, serta penguji dan mitra bestari yang perlu menilai naskah berbasis artefak. Buku ini dapat dibaca berurutan atau dipakai sebagai rujukan per bab.

Penulis adalah pencipta DonatJS dan pemilik PT Sismadi Langit Solusi. Pembaca perlu mengetahui hal ini sejak halaman pertama dan menimbang isi buku dengan kesadaran tersebut.

Kritik dan koreksi sangat diharapkan untuk edisi berikutnya.

&#91;KOTA\], \[TANGGAL\]

Wawan Sismadi

## Pernyataan Pengungkapan

**Konflik kepentingan.** Penulis adalah pencipta DonatJS, pemilik PT Sismadi Langit Solusi yang memegang merek DonatJS, dan menawarkan jasa pemasangan serta dukungan berbayar untuk template yang dibahas. Template dan DonatJS Kit sendiri gratis di bawah lisensi MIT. Buku ini bukan evaluasi independen.

**Kekayaan intelektual.** Merek DonatJS terdaftar (IDM001514641). Sistem rendering antarmuka web berbasis dokumen data terstruktur masih berstatus **permohonan** paten sederhana (S00202603129) dan belum boleh disebut telah diberi paten. Hak cipta DonatJS Kit tercatat dengan nomor EC002026252456.

**Bantuan kecerdasan artifisial.** Draf naskah disusun dengan bantuan asisten AI (Claude, Anthropic) berdasarkan kerangka dari penulis. Penulis bertanggung jawab penuh untuk memeriksa, menyunting, dan memverifikasi seluruh isi. AI tidak dicantumkan sebagai penulis.

**Keadaan informasi.** Uraian tentang katalog app.donat.id merujuk pada isi laman yang diakses 27 Desember 2026. Katalog dan fiturnya dapat berubah. Uraian PWA merujuk pada kode repositori sismadi/donatjs-app, sismadi/donatjs-kit, dan sismadi/donatjs-sso bertanggal 26 Desember 2026.

## Daftar Isi

- Bab 1. Anatomi Artefak DonatJS dalam Konteks Riset
- Bab 2. Etika Kepenulisan, Salami Slicing, dan Konflik Kepentingan
- Bab 3. Sitasi Perangkat Lunak: DataCite, Crossref, dan ORCID
- Bab 4. Perumusan Judul, Masalah, dan Batasan per Jenjang
- Bab 5. Metodologi Evaluasi
- Bab 6. Struktur Naskah, Pelaporan Artefak, dan Reproduksibilitas
- Bab 7. Pemetaan Sebelas Kelompok Katalog ke Topik Riset
- Bab 8. Contoh Lengkap: Rancangan Penelitian Aplikasi Antrian
- Bab 9. Jejak Penelitian DonatJS: Membaca Bukti secara Kritis
- Bab 10. Rekayasa Aplikasi Deklaratif: Bedah DonatJS Kit
- Bab 11. Studi Kasus Templat: dari Konfigurasi ke Pertanyaan Penelitian
- Bab 12. Dari Proposal ke Laporan Akhir
- Bab 13. Analisis Data: Contoh Hitung dari Awal
- Bab 14. Pengelolaan Data dan Paket Replikasi
- Bab 15. Sidang, Tinjauan Sejawat, dan Revisi
- Lampiran A. CITATION.cff, Matriks Modifikasi, dan CHANGELOG Riset
- Lampiran B. Daftar Periksa Pra-Submit
- Lampiran C. Katalog 127 Template
- Lampiran D. Instrumen Contoh untuk Studi Antrian
- Lampiran E. Daftar Artefak
- Lampiran F. Profil 127 Templat
- Glosarium
- Daftar Pustaka
- Tentang Penulis
- Sinopsis

## Bab 1. Anatomi Artefak DonatJS dalam Konteks Riset

Setelah membaca bab ini, pembaca diharapkan dapat menjelaskan susunan sebuah template DonatJS, membedakan artefak rekayasa dari sistem produksi, dan menyatakan batas arsitektur secara tepat.

### 1.1 Katalog sebagai titik awal

Katalog di app.donat.id memuat 127 aplikasi dalam sebelas bidang, mulai dari kasir, antrean, dan perpustakaan hingga klinik, sekolah, dan desa. Setiap aplikasi menyediakan alur kerja yang lazim: tabel dengan pencarian dan filter, formulir tambah-ubah-hapus, perpindahan status, cetak, laporan dan dasbor, serta ekspor dan impor CSV.

![Gambar 1.1 Halaman katalog DonatJS. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/katalog.png)

*Gambar 1.1 Halaman katalog DonatJS. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

### 1.2 Tiga berkas per aplikasi

Satu aplikasi terdiri atas tiga berkas utama berukuran total sekitar 14–17 KB, ditambah sw.js satu baris untuk kemampuan PWA:

| Berkas | Fungsi | Contoh pada aplikasi Antrian |
| --- | --- | --- |
| index.html | Kerangka halaman dan pemuat | index.html |
| config.js | Nama, organisasi, kolom, status, laporan, menu | config.js |
| berkas data | Data awal atau contoh | antrian.data.js |

CSS dan JavaScript bersama **tidak** berada di dalam tiga berkas tersebut. Keduanya dimuat dari kit.donat.id. Potongan konfigurasi berikut memperlihatkan bentuk pengaturannya (dipersingkat):

```js
var appInfo = {
  "nama": "Antrian",
  "organisasi": "Kantor Contoh",
  "prefix": "antrian",
  "warna": {"Menunggu": "#e0a100", "Dipanggil": "#2b9fc9"}
};
```

*Tabel 1.1 Ukuran berkas per template (127 template, commit c335a80; 1 KB = 1.024 byte).*

| Berkas | Minimum (KB) | Median (KB) | Maksimum (KB) |
| --- | --- | --- | --- |
| index.html | 4,6 | 4,7 | 4,8 |
| config.js | 8,7 | 9,7 | 11,3 |
| \*.data.js | 0,6 | 0,9 | 1,4 |
| Total tiga berkas | 14,0 | 15,2 | 17,1 |

![Gambar 1.2 Sebaran ukuran tiga berkas per template (commit c335a80).](gambar/grafik-ukuran.png)

*Gambar 1.2 Sebaran ukuran tiga berkas per template (commit c335a80).*

### 1.3 Arti “zero-dependency” secara tepat

Dalam buku ini, **zero-dependency** berarti aplikasi tidak bergantung pada pustaka atau kerangka pihak ketiga, proses build, server aplikasi, maupun basis data terpusat. Istilah ini **tidak** berarti tanpa ketergantungan apa pun. Ada tiga ketergantungan yang wajib dicatat peneliti:

1. **Kit jarak jauh.** Tampilan dan kerangka program dimuat dari kit.donat.id, sehingga kunjungan pertama memerlukan internet. Setelah itu, service worker (sw.js yang memuat pwa/sw-kit.js) menyimpan cangkang aplikasi dan berkas kit, sehingga aplikasi dapat dibuka offline. Strateginya jaringan dulu: cache dipakai saat jaringan gagal atau lebih lambat dari 4 detik. Uji perilaku ini pada perangkat studi sebelum mengklaimnya.
2. **Peramban.** Perilaku aplikasi mengikuti mesin peramban, versinya, dan pengaturan privasinya.
3. **Penyimpanan lokal.** Data disimpan di localStorage perangkat, sekitar 5 MB per alamat situs. Aplikasi pada asal (origin) yang sama berbagi ruang tersebut.

### 1.4 Artefak rekayasa, bukan sistem tervalidasi

Dalam penulisan ilmiah, 127 aplikasi diposisikan sebagai **artefak rekayasa** (software artifacts). Jumlah tersebut bukan 127 sistem produksi yang telah tervalidasi secara hukum, klinis, atau keuangan. Keberadaan demo yang berjalan membuktikan kelayakan teknis dasar, bukan kegunaan, keamanan, atau kepatuhan.

| Kekuatan untuk riset | Keterbatasan bawaan |
| --- | --- |
| Scaffolding cepat dan struktur konsisten antarmodul | Login dan SSO bersifat opsional dan setara demo, bukan kontrol akses yang aman |
| Kode kecil dan mudah diinspeksi | Data tidak tersinkron antarperangkat |
| Eksperimen sisi klien tanpa infrastruktur server | Belum ada unggah berkas serta ekspor PDF atau Excel |
| Perbandingan antardomain dengan kerangka sama | Notifikasi hanya di dalam aplikasi; belum ada push, real-time, dan integrasi API |
| Data dapat dipindahkan lewat CSV | Belum ada nomor otomatis dan pengurangan stok otomatis |

Template cocok untuk prototipe, pembelajaran, dan pemakaian satu perangkat atau satu petugas. Untuk data pribadi sensitif, rekam medis, atau transaksi berisiko tinggi, diperlukan lapisan tambahan yang dirancang dan diuji tersendiri.

### 1.5 Login dan Single Sign-On (SSO)

DonatJS Kit menyediakan login (auth.js) dan SSO sebagai modul opsional. Aplikasi DonatJS SSO (repositori sismadi/donatjs-sso) menjadi portal satu akun, dengan peran, menu per peran, delegasi, dan pengaturan akses per aplikasi. Pada konfigurasi per 26 Desember 2026, klien yang terdaftar adalah DonatJS Learn dan Niaga. Ke-127 template di app.donat.id belum mengaktifkan login atau SSO secara bawaan.

Dokumentasi kit menyatakan fitur ini hanya untuk demo dan prototipe:

- Token SSO tidak bertanda tangan sehingga dapat dipalsukan.
- Akun disimpan di penyimpanan peramban, dan setiap perangkat memiliki akunnya sendiri.
- Pembatasan hak akses berlaku di antarmuka, bukan di server, sehingga dapat dilewati lewat konsol peramban.

Penelitian boleh mengevaluasi alur dan kegunaan SSO, tetapi tidak boleh mengklaimnya sebagai pengamanan data nyata. Kontrol akses sungguhan memerlukan server dan token bertanda tangan.

#### Kemungkinan pengembangan: login berbasis peran

Portal SSO sudah mencontohkan tiga peran. Template dapat dikembangkan mengikuti pola yang sama. Tabel berikut adalah usulan, bukan fitur yang sudah aktif pada 127 template.

| Peran | Contoh hak akses |
| --- | --- |
| Admin | Seluruh menu, kelola pengguna, aplikasi, dan hak akses |
| Operator | Tugas layanan harian, ditambah hak yang didelegasikan untuk jangka waktu tertentu |
| Pengguna | Data miliknya sendiri dan menu yang diizinkan |

Karena token saat ini tidak bertanda tangan, peran istimewa sebaiknya memakai login lokal pada versi demo. Kit menyediakan pengaturan peranDitolak untuk itu.

#### Kemungkinan pengembangan: server SSO

Untuk pemakaian nyata, penerbit identitas perlu dipindahkan dari peramban ke server. Rancangan ini belum diimplementasikan. Komponen minimalnya:

- Autentikasi dan penyimpanan hash kata sandi di server.
- Protokol baku seperti OpenID Connect dengan alur authorization code dan PKCE.
- Token bertanda tangan (misalnya JWT) yang diperiksa penerbit, audiens, dan masa berlakunya.
- Pemeriksaan peran di server pada setiap permintaan data.
- Pencabutan sesi, pembatasan percobaan login, dan log audit.

Login di server saja tidak melindungi data yang tetap berada di localStorage. Data yang memerlukan kontrol akses harus ikut disimpan dan diperiksa di server. Akibatnya, aplikasi tidak lagi tanpa backend, dan perilaku offline perlu dirancang serta diuji ulang. Perbandingan antara SSO sisi klien dan server SSO dapat menjadi topik penelitian S2.

### 1.6 Komponen Bersama: Notifikasi, CSV, dan SVG

Komponen berikut berasal dari DonatJS Kit, sehingga dalam naskah penelitian dicatat sebagai bagian bawaan, bukan kontribusi peneliti.

#### Notifikasi dan PWA

Kit menyediakan notifikasi di dalam aplikasi (notif.js): ikon lonceng, penanda jumlah belum dibaca, dan daftar pemberitahuan. Isinya dihitung dari baris data yang berstatus menunggu tindakan, ditambah pesan masuk bila modul pesan dimuat. Status sudah dibaca disimpan di localStorage.

Service worker pada PWA membuka kemungkinan notifikasi sistem, tetapi per 26 Desember 2026 kit belum mengimplementasikannya. Pengembangannya memerlukan izin pengguna dan penanganan notifikasi pada service worker. Pengiriman saat aplikasi tertutup (Web Push) juga memerlukan server pengirim. Dukungan perlu diuji per peramban dan perangkat.

#### Ekspor dan impor CSV

- Ekspor memakai pemisah titik koma dan UTF-8 dengan BOM.
- Impor mengenali koma, titik koma, dan tab, dengan batas 500 baris dan 1 MB per berkas.
- Nilai angka dan tanggal divalidasi saat impor.
- Teks yang diawali =, +, -, atau @ diberi tanda petik saat ekspor agar tidak dijalankan sebagai rumus.

Perilaku ini dapat diuji dengan skenario pada Bab 8.5.

#### Komponen bersama SVG

Ikon ditulis sebagai elemen gambar yang otomatis diganti menjadi SVG oleh svg/svg.js, dengan data dari svg/svg.data.js. Format atributnya adalah nama/ukuran/warna/opasitas/animasi; bagian setelah nama bersifat opsional.

```html
<img data-src="?bel/32x32" alt="Notifikasi">
<img data-src="?house/48/#22c55e" alt="Beranda">
<img data-gen="kasir/0/prop" alt="Ilustrasi kasir">
```

Baris ketiga memakai generator ilustrasi (svg/gen.js) dengan format slug/varian/mode. Ikon baru dapat ditambahkan sebagai nama dan data path di svg.data.js. Karena warna ikon mengikuti variabel tema, satu pustaka dapat dipakai lintas aplikasi. Manfaat terhadap ukuran berkas atau kecepatan perlu diukur, bukan diasumsikan.

### 1.7 Latihan

Buka satu demo. Catat berkas yang dimuat peramban, lokasi penyimpanan data, dan tiga hal yang tidak dapat dilakukan aplikasi itu. Catatan ini adalah bahan awal subbab keterbatasan.

## Bab 2. Etika Kepenulisan, Salami Slicing, dan Konflik Kepentingan

Memakai template milik sendiri atau milik pembimbing bukan pelanggaran etika selama transparansi dijaga. Rujukan nasional yang perlu diperiksa pembaca adalah Permendikbudristek Nomor 39 Tahun 2021 tentang integritas akademik beserta peraturan perguruan tinggi masing-masing.

### 2.1 Plagiasi dan atribusi kabur

Pisahkan secara eksplisit empat lapisan berikut di dalam naskah:

1. Bagian bawaan kit DonatJS.
2. Konfigurasi dan data bawaan template.
3. Pustaka atau layanan pihak ketiga yang ditambahkan.
4. Kode, konfigurasi, model, dan data yang dibuat peneliti.

Mengubah nama organisasi dan warna adalah **kustomisasi**, bukan kontribusi penelitian. Kontribusi muncul dari pertanyaan yang dijawab, mekanisme yang dirancang, atau bukti yang dihasilkan.

### 2.2 Salami slicing dan inflasi DOI

Memecah 127 aplikasi menjadi 127 DOI untuk mengejar makalah yang hampir identik menurunkan kredibilitas. Gunakan satu DOI konsep untuk katalog atau bundel, lalu DOI versi hanya untuk rilis yang benar-benar diuji.

Sebelum memecah penelitian menjadi dua makalah, ajukan tiga pertanyaan. Apakah pertanyaan penelitiannya berbeda? Apakah data atau buktinya berbeda? Apakah pembaca makalah kedua memperoleh pengetahuan baru tanpa membaca ulang hal yang sama? Jika dua jawaban adalah tidak, gabungkan.

### 2.3 Konflik kepentingan peran ganda

Ketika pembimbing sekaligus pencipta artefak mengevaluasinya bersama mahasiswa, ada risiko bias konfirmasi dan tekanan sosial pada responden. Kendalikan dengan cara berikut:

- Tetapkan hipotesis, metrik, dan kriteria keberhasilan **sebelum** data dikumpulkan.
- Gunakan instrumen baku dan tugas objektif, bukan hanya persepsi.
- Libatkan pengumpul atau penganalisis data yang tidak terlibat dalam pembuatan artefak bila memungkinkan.
- Anonimkan data dan hindari merekrut mahasiswa yang sedang dinilai oleh peneliti.
- Laporkan hasil negatif.
- Cantumkan pernyataan Competing Interests dan peran CRediT.

Contoh pernyataan: “Penulis kedua adalah pencipta DonatJS dan pemilik perusahaan yang menawarkan jasa berbayar terkait artefak tersebut. Ia tidak terlibat dalam rekrutmen responden maupun penilaian tugas.” Cantumkan hanya jika kalimat tersebut benar.

### 2.4 Persetujuan responden dan data pribadi

Penelitian yang melibatkan manusia memerlukan persetujuan berdasarkan informasi (informed consent) dan, bila disyaratkan institusi, persetujuan etik. Pengolahan data pribadi perlu memperhatikan Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi. Gunakan data fiktif untuk demonstrasi. Jangan memasukkan data nyata pasien atau warga ke template tanpa kontrol akses.

### 2.5 Penggunaan AI generatif

Ungkapkan alat yang dipakai dan untuk apa. AI tidak dapat menjadi penulis karena tidak dapat memikul tanggung jawab. Periksa setiap rujukan hasil AI ke sumber aslinya. Kebijakan jurnal berbeda-beda, jadi baca petunjuk penulis sebelum mengirim.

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

## Bab 3. Sitasi Perangkat Lunak: DataCite, Crossref, dan ORCID

Kredibilitas dibangun dengan memisahkan fungsi pengenal yang saling merujuk.

| Pengenal | Umumnya untuk | Yang dikunci |
| --- | --- | --- |
| DOI DataCite (misalnya via Zenodo atau Figshare) | Perangkat lunak dan data | Snapshot kode, konfigurasi, lisensi, versi |
| DOI Crossref (via jurnal atau prosiding) | Naskah ilmiah | Metode, eksperimen, temuan |
| ORCID iD | Orang | Identitas penulis dan daftar karyanya |

### 3.1 Concept DOI dan Version DOI

Zenodo menyediakan DOI konsep yang mewakili seluruh versi dan DOI versi untuk satu rilis. Gunakan DOI konsep untuk menyebut DonatJS secara umum. Gunakan DOI versi untuk eksperimen. Jika belum ada DOI, cantumkan tag rilis dan hash commit, lalu arsipkan salinannya.

### 3.2 Arsipkan juga kit-nya

Karena kit dimuat dari kit.donat.id, mengarsipkan tiga berkas template saja **tidak cukup**. Isi kit di alamat tersebut dapat berubah setelah eksperimen, dan service worker yang mengutamakan jaringan akan mengambil versi baru saat perangkat online. Variabel self.donatKit di sw.js dapat mengarahkan cache ke salinan kit lain; alamat di index.html juga harus diganti. Paket replikasi harus memuat salinan kit persis seperti yang diuji, sepanjang lisensinya mengizinkan, beserta checksum SHA-256. Arahkan template uji ke salinan lokal itu.

### 3.3 Relasi metadata

| Relasi DataCite | Contoh pemakaian |
| --- | --- |
| IsSupplementTo | Arsip kode melengkapi artikel |
| References | Artefak studi merujuk karya lain |
| IsPartOf | Modul merupakan bagian dari bundel |
| IsDerivedFrom | Artefak studi diturunkan dari template |

### 3.4 Format sitasi artefak

Pola umum (sesuaikan dengan gaya jurnal):

> &#91;Penulis\]. (\[Tahun\]). \[Judul perangkat lunak\] (Versi \[x.y.z\]) \[Perangkat lunak\]. \[Repositori\]. https://doi.org/\[DOI\]

Prinsip sitasi perangkat lunak FORCE11 menekankan pengakuan, pengenal unik, persistensi, aksesibilitas, dan kekhususan versi (Smith dkk., 2016). Hindari menjadikan URL repositori mentah atau tangkapan layar mesin pencari sebagai satu-satunya rujukan.

### 3.5 Sinkronisasi ORCID

Pastikan setiap penulis memiliki ORCID iD, cantumkan di naskah dan di metadata arsip, lalu periksa apakah entri perangkat lunak dan publikasi muncul di profil. Sinkronisasi otomatis tidak selalu terjadi, sehingga perlu dicek manual.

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

## Bab 4. Perumusan Judul, Masalah, dan Batasan per Jenjang

Judul harus mencerminkan porsi rekayasa dan porsi pembuktian, bukan menyalin nama template.

| Jenjang | Fokus utama | Pola judul | Batasan wajib |
| --- | --- | --- | --- |
| S1 (skripsi) | Adaptasi domain, usability, alur CSV dan cetak | Adaptasi Alur Kerja \[Domain\] Berbasis Template DonatJS dan Evaluasi Kebergunaannya | Sebutkan modul yang diubah dan yang bawaan |
| S2 (tesis) | Perbandingan arsitektur, efisiensi, adopsi | Analisis Efisiensi Sisi Klien dan Faktor Adopsi Aplikasi Berbasis Konfigurasi pada \[Konteks\] | Ada baseline setara atau instrumen kuantitatif tervalidasi |
| S3 (disertasi) | Kebaruan model atau mekanisme, generalisasi | Model Rendering dan Validasi Artefak Sisi Klien Berbasis Dokumen Terstruktur untuk \[Masalah\] | Argumentasi teoretis, ancaman validitas, artefak terarsip |

Tabel ini panduan umum. Ketentuan program studi dan promotor tetap berlaku.

### 4.1 Dari keluhan ke masalah penelitian

Keluhan seperti “pencatatan masih manual” belum merupakan masalah penelitian. Naikkan bertahap:

1. **Gejala:** petugas mencatat antrean di kertas.
2. **Masalah praktis:** rekap harian lambat dan sering salah.
3. **Kesenjangan pengetahuan:** belum diketahui apakah aplikasi berbasis konfigurasi tanpa server menurunkan waktu dan kesalahan rekap pada petugas non-teknis.
4. **Pertanyaan penelitian:** “Seberapa besar perbedaan waktu penyelesaian dan tingkat kesalahan rekap antara pencatatan kertas dan aplikasi Antrian hasil adaptasi?”

### 4.2 Rumus batasan

Batasan yang baik menyebut template dan versi, konteks pengguna, perangkat, hal yang diukur, dan hal yang tidak diklaim. Contoh: “Penelitian menguji template Antrian versi \[tag\] yang diadaptasi untuk satu loket layanan pada satu perangkat. Penelitian tidak menguji pemakaian multi-petugas, sinkronisasi data, atau keamanan terhadap penyerang yang menguasai perangkat.”

### 4.3 Kesalahan umum pada judul

- Menulis “Sistem Informasi Terintegrasi” padahal data tidak tersinkron antarperangkat.
- Menulis “aman” tanpa model ancaman.
- Menulis “offline” tanpa menyebut syarat pemuatan pertama dan hasil uji pada perangkat studi.
- Menulis “model baru” untuk perubahan label dan warna.

### 4.4 Matriks keselarasan

Sebelum menulis Bab 1 naskah, susun satu tabel yang menghubungkan masalah sampai klaim. Baris yang kosong menandakan pertanyaan yang tidak akan terjawab atau pengukuran yang tidak diperlukan.

| Pertanyaan penelitian | Data yang dikumpulkan | Metrik | Analisis | Klaim terjauh yang boleh ditulis |
| --- | --- | --- | --- | --- |
| Apakah waktu rekap berbeda? | Waktu tiap tugas pada dua kondisi | Time-on-task (detik) | Uji berpasangan sesuai sebaran | Berbeda atau tidak pada tugas, perangkat, dan peserta yang diuji |
| Apakah kesalahan rekap berbeda? | Rekap peserta dan kunci jawaban | Error rate | Uji berpasangan sesuai sebaran | Berbeda atau tidak pada set data uji |
| Bagaimana persepsi petugas? | Kuesioner SUS dan wawancara | Skor SUS, tema wawancara | Deskriptif | Persepsi peserta studi, bukan seluruh petugas |

Kolom terakhir diisi **sebelum** data dikumpulkan agar kesimpulan tidak melebar setelah hasil terlihat.

### 4.5 Contoh perumusan per jenjang

Satu konteks yang sama, antrean layanan, dapat diangkat pada tiga kedalaman. Contoh berikut bersifat ilustratif.

| Unsur | S1 | S2 | S3 |
| --- | --- | --- | --- |
| Pertanyaan | Apakah petugas dapat menyelesaikan tugas antrean dengan template yang diadaptasi, dan bagaimana kebergunaannya? | Seberapa berbeda kinerja dan faktor penerimaan antara aplikasi berbasis konfigurasi dan baseline setara? | Dalam kondisi apa deskripsi data terstruktur cukup untuk membentuk antarmuka yang benar, dan kapan gagal? |
| Kontribusi | Adaptasi domain dan bukti kebergunaan | Bukti perbandingan yang terkendali | Model atau mekanisme beserta batas berlakunya |
| Peran template | Artefak yang diadaptasi | Salah satu perlakuan yang dibandingkan | Kasus uji untuk model |
| Bukti minimal | Uji tugas, SUS, matriks modifikasi | Baseline setara fungsi, sampel beralasan, instrumen tervalidasi | Argumentasi teoretis, uji lintas domain, contoh yang membantah |
| Kesalahan umum | Hanya menampilkan tangkapan layar | Baseline lebih miskin fitur | Menyebut kerangka yang sudah ada sebagai model baru |

Pada jenjang S3, mekanisme rendering DonatJS Kit adalah karya yang sudah ada. Kebaruan harus terletak pada hal yang belum dijawab oleh kit dan literatur terdahulu.

### 4.6 Menyatakan ruang lingkup dan asumsi

Pisahkan tiga hal yang sering tercampur:

- **Batasan** adalah pilihan peneliti, misalnya hanya satu loket.
- **Keterbatasan** adalah hal yang membatasi kekuatan temuan, misalnya uji di ruang simulasi.
- **Asumsi** adalah hal yang dianggap benar tanpa diuji, misalnya peserta sudah terbiasa memakai peramban.

### 4.7 Menulis kalimat kontribusi

Gunakan pola: untuk **siapa**, dalam **konteks** apa, penelitian menghasilkan **apa**, dibuktikan dengan **apa**.

- Lemah: "Penelitian ini membuat aplikasi antrean modern."
- Lebih kuat: "Penelitian ini mendokumentasikan adaptasi template Antrian untuk satu loket dan membandingkan waktu serta kesalahan rekapnya dengan pencatatan kertas."

Hindari kata "pertama", "baru", atau "unggul" tanpa penelusuran pustaka dan pembanding.

### 4.8 Latihan

Pilih satu template. Tulis gejala, masalah praktis, kesenjangan pengetahuan, dan pertanyaan penelitian dalam satu kalimat masing-masing. Lengkapi matriks keselarasan, lalu minta rekan menunjuk satu klaim di kolom terakhir yang melebihi datanya.

## Bab 5. Metodologi Evaluasi

Agar naskah tidak terbaca sebagai brosur fitur, pilih jalur evaluasi yang menjawab pertanyaan penelitian.

### 5.1 Design Science Research sebagai payung

Penelitian berbasis artefak dapat dibingkai dengan Design Science Research (Hevner dkk., 2004). Peffers dkk. (2007) menyusun prosesnya dalam enam aktivitas:

| Aktivitas | Penerapan pada template DonatJS |
| --- | --- |
| Identifikasi masalah dan motivasi | Observasi alur kerja nyata dan data awal |
| Penetapan tujuan solusi | Metrik keberhasilan yang terukur |
| Perancangan dan pengembangan | Adaptasi template; dokumentasi perubahan |
| Demonstrasi | Penggunaan pada skenario nyata atau simulasi |
| Evaluasi | Pengujian tugas, kinerja, atau audit teknis |
| Komunikasi | Naskah, arsip kode, paket replikasi |

### 5.2 Studi perilaku dan usability

Ukur performa dan persepsi secara terpisah.

| Metrik | Definisi operasional |
| --- | --- |
| Task completion rate | Tugas selesai benar tanpa bantuan / tugas yang dicoba |
| Time-on-task | Detik dari instruksi dibaca sampai tugas dinyatakan selesai |
| Error rate | Jumlah kesalahan / jumlah peluang kesalahan yang didefinisikan |
| Integritas impor-ekspor | Sel yang identik setelah ekspor lalu impor / total sel |
| SUS | System Usability Scale, 10 butir, skor 0–100 |

**Penskoran SUS** (Brooke, 1996). Untuk butir bernomor ganjil, kurangi jawaban dengan 1. Untuk butir bernomor genap, kurangkan jawaban dari 5. Jumlahkan lalu kalikan 2,5. Skor SUS **bukan persentase**. Gunakan terjemahan Indonesia yang telah diuji validitasnya dan sebutkan sumbernya. Tafsiran kata sifat dapat merujuk Bangor dkk. (2008).

Ukuran sampel harus diberi alasan: analisis daya (power analysis) untuk uji hipotesis, atau argumen saturasi untuk studi formatif. Jangan menyalin angka “30 responden” tanpa alasan.

### 5.3 Evaluasi arsitektur dan kinerja

Bandingkan dengan baseline yang **setara fungsinya**. Ukur ukuran transfer (termasuk kit, bukan hanya tiga berkas), waktu muat pertama dan kunjungan ulang, pemakaian memori, serta perilaku saat jaringan terputus. Kunci perangkat, peramban, dan kondisi jaringan. Ulangi pengukuran dan laporkan median serta sebarannya.

Ukuran 14–17 KB per aplikasi tidak boleh dibandingkan langsung dengan ukuran total aplikasi lain yang sudah memuat kerangkanya.

### 5.4 Kajian keamanan terukur

Hindari klaim umum. Tulis model ancaman: aset, pelaku, jalur serangan, dan yang di luar lingkup.

| Vektor | Pertanyaan uji |
| --- | --- |
| Injeksi lewat formulir atau CSV | Apakah teks berisi HTML atau skrip ditampilkan sebagai teks? |
| Injeksi formula CSV | Apakah sel berawalan =, +, -, atau @ dinetralkan saat diekspor ke lembar kerja? |
| Penyimpanan lokal | Siapa yang dapat membaca localStorage pada perangkat bersama? |
| Asal bersama | Dapatkah satu aplikasi membaca data aplikasi lain pada origin yang sama? |
| Rantai pasok kit | Apa dampaknya jika berkas kit di server diubah? Apakah integritasnya diverifikasi? |
| Kehilangan data | Apa yang terjadi saat data peramban dihapus atau kuota penuh? |

Skrip dari kit berjalan dengan hak penuh halaman. Untuk penggunaan nyata, pertimbangkan hosting kit sendiri dengan versi terkunci atau Subresource Integrity. Lakukan pengujian hanya pada sistem yang Anda miliki atau yang izinnya Anda pegang.

### 5.5 Analisis data

Tentukan uji sebelum melihat hasil. Untuk perbandingan dua kondisi pada orang yang sama, uji-t berpasangan dipakai bila selisihnya mendekati normal, atau Wilcoxon signed-rank bila tidak. Laporkan ukuran efek dan interval kepercayaan, bukan hanya nilai p. Acak urutan kondisi untuk mengurangi efek belajar. Untuk studi kasus, triangulasikan observasi, wawancara, dan log (Runeson & Höst, 2009).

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

## Bab 6. Struktur Naskah, Pelaporan Artefak, dan Reproduksibilitas

### 6.1 Struktur artikel

1. **Pendahuluan:** masalah domain, kesenjangan, tujuan, dan kontribusi.
2. **Tinjauan pustaka dan posisi artefak:** software reuse (Krueger, 1992), arsitektur sisi klien, dan rujukan artefak DonatJS.
3. **Metode dan konfigurasi artefak:** identitas template, versi atau DOI, matriks perubahan, skenario uji, etika, dan bias.
4. **Hasil:** metrik, temuan, atau log tanpa interpretasi.
5. **Pembahasan dan keterbatasan:** makna temuan, ancaman validitas, dampak ketiadaan backend.
6. **Kesimpulan dan ketersediaan artefak:** jawaban atas pertanyaan penelitian serta tautan permanen.

### 6.2 Pernyataan kontribusi yang jujur

Pola: “Kerangka rendering, tabel, cetak, dan CSV berasal dari DonatJS Kit. Penelitian ini menambahkan \[X\], mengubah \[Y\], dan mengevaluasi \[Z\].”

### 6.3 Ancaman validitas

| Jenis | Contoh pada studi berbasis template | Mitigasi |
| --- | --- | --- |
| Internal | Efek belajar antar-kondisi | Pengacakan urutan |
| Konstruk | “Efisien” hanya diukur dari ukuran berkas | Beberapa metrik dengan definisi jelas |
| Eksternal | Satu kantor, satu perangkat | Batasi generalisasi; replikasi |
| Reliabilitas | Kit berubah setelah uji | Arsip salinan dan checksum |

### 6.4 Isi paket replikasi

- Tiga berkas template dan salinan kit yang diuji, dengan checksum.
- Data fiktif atau data teranonimkan.
- Protokol tugas, instrumen, dan skrip analisis.
- Versi peramban, spesifikasi perangkat, dan tanggal uji.
- README, lisensi, CITATION.cff, dan CHANGELOG riset.

Uji paket itu di komputer lain sebelum mengirim naskah. Template DonatJS dan kitnya berlisensi MIT, sehingga salinannya boleh diarsipkan asalkan pemberitahuan hak cipta dan lisensi disertakan. Untuk komponen atau data lain yang berlisensi terbatas, jangan unggah tanpa izin; nyatakan cara penguji memperoleh akses.

### 6.5 Menulis subbab artefak

Subbab artefak pada bagian metode sebaiknya menjawab lima pertanyaan secara berurutan: artefak apa, versi mana, apa yang diubah, di lingkungan apa diuji, dan di mana dapat diperoleh. Kerangka paragrafnya:

> Penelitian memakai template \[nama\] dari repositori sismadi/donatjs-app pada commit \[hash\] dan DonatJS Kit pada commit \[hash\]. Peneliti mengubah \[daftar berkas\] sebagaimana dirinci pada matriks modifikasi. Pengujian dilakukan pada \[perangkat, sistem operasi, peramban, versi\] tanggal \[rentang\]. Salinan artefak yang diuji tersedia di \[arsip\].

Catat commit kit dan commit template secara terpisah, karena keduanya berada di repositori berbeda dan berubah sendiri-sendiri.

### 6.6 Contoh matriks modifikasi

Contoh ilustratif untuk adaptasi template Antrian:

| Komponen | Status | Alasan | Bukti |
| --- | --- | --- | --- |
| index.html | Configured | Judul halaman; alamat kit diarahkan ke salinan lokal | \[commit\] |
| sw.js | Configured | Alamat kit lokal lewat self.donatKit | \[commit\] |
| config.js | Configured | Layanan, loket, status, laporan | \[commit, uji T1–T6\] |
| antrian.data.js | Replaced | Data fiktif sesuai skenario | \[commit\] |
| Kit | Unchanged | Tidak ada perubahan | \[checksum\] |

Bila sebuah kebutuhan memaksa perubahan pada kit, status kit menjadi **Extended** dan perubahan itu dijelaskan sebagai kode buatan peneliti, lengkap dengan ujinya.

### 6.7 Struktur paket replikasi

```text
paket-replikasi/
  README.md          cara menjalankan dan mengulang uji
  LICENSE
  CITATION.cff
  CHANGELOG.md
  app/               template yang diuji
  kit/               salinan kit yang diuji
  data/              data fiktif atau teranonimkan
  protokol/          tugas, instrumen, lembar persetujuan (kosong)
  analisis/          skrip dan keluaran
  SHA256SUMS         sidik semua berkas
```

Pada sistem Linux, daftar checksum dibuat dan diperiksa dari dalam folder paket:

```bash
find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
sha256sum -c SHA256SUMS
```

Checksum membuktikan bahwa berkas tidak berubah sejak daftar dibuat. Ia tidak membuktikan bahwa berkas itu yang dipakai saat eksperimen, sehingga buat daftarnya **sebelum** pengumpulan data.

### 6.8 Menjalankan salinan lokal

1. Salin template ke `app/` dan kit ke `kit/`.
2. Di `app/index.html`, ganti semua `https://kit.donat.id/` dengan alamat server lokal kit.
3. Bila PWA diuji, atur self.donatKit di sw.js dan arahkan importScripts ke salinan yang sama.
4. Sajikan `app/` dan `kit/` lewat server statis. Untuk uji PWA, server kit harus mengirim header CORS.
5. Periksa di panel jaringan peramban bahwa tidak ada berkas yang masih diambil dari kit.donat.id.

Langkah terakhir penting: satu alamat yang terlewat membuat hasil replikasi bergantung pada kit yang dapat berubah.

### 6.9 Melaporkan penyimpangan

Catat setiap perbedaan antara rencana dan pelaksanaan, misalnya peserta yang gugur, tugas yang diperbaiki setelah studi pendahuluan, atau pembaruan peramban di tengah pengumpulan data. Laporkan beserta dampaknya. Penyimpangan yang dilaporkan lebih dapat dipercaya daripada pelaksanaan yang tampak sempurna tanpa catatan.

### 6.10 Kalimat yang berlebihan dan yang sesuai bukti

| Bagian | Berlebihan | Sesuai bukti |
| --- | --- | --- |
| Abstrak | "Sistem terintegrasi dan aman." | "Prototipe satu perangkat tanpa sinkronisasi data." |
| Metode | "Aplikasi dikembangkan dari awal." | "Aplikasi diadaptasi dari template Antrian; perubahan dirinci pada matriks." |
| Hasil | "Aplikasi terbukti efektif." | "Median waktu tugas adalah [nilai] detik." |
| Kesimpulan | "Dapat diterapkan di semua instansi." | "Temuan berlaku pada konteks uji; konteks lain perlu replikasi." |

### 6.11 Matriks klaim dan bukti

Daftar setiap klaim di abstrak dan kesimpulan, lalu tunjuk buktinya. Klaim tanpa bukti dihapus atau dipindahkan ke saran.

| Klaim | Bukti | Lokasi di naskah | Batas |
| --- | --- | --- | --- |
| Dapat dibuka offline setelah kunjungan pertama | Uji mode pesawat pada perangkat studi | [subbab] | Perangkat dan peramban yang diuji |
| Data CSV utuh setelah ekspor-impor | Skenario C1 sampai C7 (Bab 8.5) | [subbab] | Berkas uji yang dipakai |
| Mudah digunakan | Skor SUS dan uji tugas | [subbab] | Partisipan studi |

### 6.12 Latihan

Susun paket replikasi untuk satu template yang belum diubah. Minta rekan menjalankannya di komputer lain hanya dengan README. Setiap pertanyaan yang ia ajukan menunjukkan isi README yang kurang.

## Bab 7. Pemetaan Sebelas Kelompok Katalog ke Topik Riset

Pengelompokan berikut **disusun penulis untuk keperluan buku ini** berdasarkan urutan katalog. Nama kelompok bukan kategori resmi di app.donat.id. Daftar lengkap ada di Lampiran C.

| No | Kelompok (jumlah) | Contoh pertanyaan riset | Fokus evaluasi | Batas yang wajib dinyatakan |
| --- | --- | --- | --- | --- |
| 1 | Operasional harian dan jasa (9) | Apakah alur status mengurangi tiket terlewat? | Waktu layanan, kesalahan status | Satu perangkat |
| 2 | Niaga dan perdagangan (12) | Seberapa akurat rekap penjualan dibanding catatan manual? | Rekonsiliasi CSV | Tanpa pembayaran online; stok tidak otomatis berkurang |
| 3 | Keuangan (9) | Apakah jurnal berpasangan membantu menemukan selisih? | Akurasi pencatatan | Bukan sistem akuntansi atau pajak resmi |
| 4 | Pemesanan, jadwal, dan perjalanan (12) | Bagaimana pengguna mendeteksi bentrok jadwal? | Konflik slot, kejelasan status | Deteksi bentrok otomatis harus diuji dulu, jangan diasumsikan |
| 5 | Pendidikan dan riset (14) | Apakah aplikasi terpakai pada perangkat berspesifikasi rendah? | Aksesibilitas, alur verifikasi | Login/SSO demo tidak memadai untuk ujian berisiko tinggi |
| 6 | Pemerintahan dan administrasi (11) | Apakah status permohonan lebih mudah ditelusuri? | Keterlacakan berkas | Tanpa integrasi lintas instansi |
| 7 | Kesehatan, SDM, dan sosial (19) | Bagaimana petugas memahami batas privasi? | Privasi, risiko regulasi | Data fiktif saja tanpa lapisan keamanan |
| 8 | Aset, industri, dan lingkungan (11) | Apakah jadwal pemeliharaan lebih sering dipatuhi? | Kelengkapan catatan | Tanpa sensor, GPS, atau peta |
| 9 | Komunikasi, konten, dan media (10) | Apakah alur draf-review-terbit dipahami tim kecil? | Kejelasan peran | Hak akses hanya di peramban; tanpa SSR/SEO |
| 10 | Pribadi, acara, dan utilitas (12) | Faktor apa yang memengaruhi pemakaian berulang? | Retensi, kemudahan | Polling tanpa jaminan anonimitas kriptografis |
| 11 | Teknologi dan pemantauan (8) | Seberapa layak pencatat manual sebagai prototipe dasbor? | Kelengkapan informasi | Tanpa pengumpulan data otomatis |

Subbab berikut memberi satu contoh per kelompok. Nama tabel dan alur status dibaca dari repositori donatjs-app (commit c335a80, 26 Desember 2026). Gagasan penelitiannya adalah usulan penulis dan belum diuji. Gagasan S1 dan S2 dapat diperdalam atau disempitkan sesuai ketentuan program studi.

![Gambar 7.1 Jumlah template per kelompok (pengelompokan susunan penulis).](gambar/grafik-kelompok.png)

*Gambar 7.1 Jumlah template per kelompok (pengelompokan susunan penulis).*

### 7.1 Operasional harian dan jasa

**Contoh template:** Antrian. **Tabel:** layanan, loket, tiket. **Alur status:** Menunggu → Dipanggil → Selesai.

- **Arah S1:** Adaptasi alur satu loket dan uji tugas.
- **Arah S2:** Perbandingan dengan pencatatan kertas pada tugas rekap.
- **Ukuran:** Waktu rekap, kesalahan status, tiket terlewat.
- **Perhatikan:** Template lain: Kasir (penjualan: Draft → Dibayar → Selesai) dan Helpdesk (tiket: Baru → Diproses → Selesai). Layar antrean di perangkat lain tidak tersinkron.

![Gambar 7.2 Dashboard templat Antrian (data contoh bawaan, commit c335a80).](gambar/antrian-dashboard.png)

*Gambar 7.2 Dashboard templat Antrian (data contoh bawaan, commit c335a80).*

### 7.2 Niaga dan perdagangan

**Contoh template:** Marketplace. **Tabel:** pembeli, produk, penjual, pesanan, pesanan_item. **Alur status:** Baru → Dibayar → Dikirim → Selesai.

- **Arah S1:** Adaptasi pencatatan pesanan satu usaha.
- **Arah S2:** Akurasi rekap dibanding cara yang berjalan.
- **Ukuran:** Selisih total, waktu rekap, integritas CSV.
- **Perhatikan:** Status Dibayar diisi pengguna, bukan hasil konfirmasi pembayaran. Pada WMS (mutasi: Draft → Disetujui → Selesai), stok tidak berubah otomatis.

![Gambar 7.3 Dashboard templat Marketplace (data contoh bawaan, commit c335a80).](gambar/marketplace-dashboard.png)

*Gambar 7.3 Dashboard templat Marketplace (data contoh bawaan, commit c335a80).*

### 7.3 Keuangan

**Contoh template:** Keuangan dan Akuntansi. **Tabel:** akun, jurnal, jurnal_item. **Alur status:** Draft → Posting.

- **Arah S1:** Pencatatan jurnal dengan data fiktif.
- **Arah S2:** Kemampuan pengguna menemukan selisih debit dan kredit.
- **Ukuran:** Selisih terdeteksi, kesalahan entri, waktu koreksi.
- **Perhatikan:** Template menghitung Selisih, tetapi peneliti harus menguji apakah jurnal tidak seimbang masih dapat diposting.

![Gambar 7.4 Dashboard templat Keuangan dan Akuntansi (data contoh bawaan, commit c335a80).](gambar/keuangan-akuntansi-dashboard.png)

*Gambar 7.4 Dashboard templat Keuangan dan Akuntansi (data contoh bawaan, commit c335a80).*

### 7.4 Pemesanan, jadwal, dan perjalanan

**Contoh template:** Reservasi Hotel. **Tabel:** kamar, tamu, reservasi. **Alur status:** Dipesan → Checkin → Checkout → Batal.

- **Arah S1:** Alur pemesanan satu penginapan kecil.
- **Arah S2:** Perancangan dan uji aturan pencegahan bentrok.
- **Ukuran:** Bentrok lolos, waktu pencarian slot, kesalahan status.
- **Perhatikan:** Kit tidak memuat pemeriksaan bentrok jadwal; bila dibuat, itu kontribusi peneliti. Lihat 7.12 tentang status Batal.

![Gambar 7.5 Dashboard templat Reservasi Hotel (data contoh bawaan, commit c335a80).](gambar/reservasi-hotel-dashboard.png)

*Gambar 7.5 Dashboard templat Reservasi Hotel (data contoh bawaan, commit c335a80).*

### 7.5 Pendidikan dan riset

**Contoh template:** CBT dan Ujian Online. **Tabel:** ujian, peserta, hasil. **Alur status:** Terdaftar → Dinilai.

- **Arah S1:** Administrasi ujian latihan.
- **Arah S2:** Kegunaan pada perangkat berspesifikasi rendah.
- **Ukuran:** Tugas selesai, waktu muat, hambatan aksesibilitas.
- **Perhatikan:** Template ini mencatat hasil. Untuk ujian resmi diperlukan server, identitas yang sah, dan pengamanan soal.

![Gambar 7.6 Dashboard templat CBT dan Ujian Online (data contoh bawaan, commit c335a80).](gambar/cbt-ujian-dashboard.png)

*Gambar 7.6 Dashboard templat CBT dan Ujian Online (data contoh bawaan, commit c335a80).*

### 7.6 Pemerintahan dan administrasi

**Contoh template:** Perizinan Online. **Tabel:** jenis, permohonan, tindak_permohonan. **Alur status:** Diajukan → Verifikasi → Terbit.

- **Arah S1:** Penelusuran status permohonan di satu meja layanan.
- **Arah S2:** Perbandingan keterlacakan dengan buku agenda.
- **Ukuran:** Waktu menemukan berkas, status keliru, tindak lanjut hilang.
- **Perhatikan:** Pemohon tidak dapat memantau dari perangkatnya sendiri karena data tidak tersinkron.

![Gambar 7.7 Dashboard templat Perizinan Online (data contoh bawaan, commit c335a80).](gambar/perizinan-online-dashboard.png)

*Gambar 7.7 Dashboard templat Perizinan Online (data contoh bawaan, commit c335a80).*

### 7.7 Kesehatan, SDM, dan sosial

**Contoh template:** Rekam Medis (Pencatat). **Tabel:** poli, pasien, kunjungan, tindakan. **Alur status:** Dicatat → Dibayar.

- **Arah S1:** Uji alur pencatatan dengan pasien fiktif.
- **Arah S2:** Kajian pemahaman privasi dan rancangan kontrol akses.
- **Ukuran:** Kesalahan entri, temuan model ancaman.
- **Perhatikan:** Jangan memakai data pasien nyata. Data kesehatan memerlukan persetujuan etik dan pengamanan di server.

![Gambar 7.8 Dashboard templat Rekam Medis (Pencatat) (data contoh bawaan, commit c335a80).](gambar/rekam-medis-dashboard.png)

*Gambar 7.8 Dashboard templat Rekam Medis (Pencatat) (data contoh bawaan, commit c335a80).*

### 7.8 Aset, industri, dan lingkungan

**Contoh template:** Manajemen Aset. **Tabel:** kategori, aset, pemeliharaan. **Alur status:** Direncanakan → Berjalan → Selesai.

- **Arah S1:** Pencatatan pemeliharaan satu unit kerja.
- **Arah S2:** Pengaruh pencatatan terhadap kepatuhan jadwal.
- **Ukuran:** Kelengkapan catatan, pemeliharaan terlambat.
- **Perhatikan:** Perubahan kepatuhan perlu pengamatan jangka panjang dan data sebelum penerapan.

![Gambar 7.9 Dashboard templat Manajemen Aset (data contoh bawaan, commit c335a80).](gambar/manajemen-aset-dashboard.png)

*Gambar 7.9 Dashboard templat Manajemen Aset (data contoh bawaan, commit c335a80).*

### 7.9 Komunikasi, konten, dan media

**Contoh template:** CMS. **Tabel:** seksi, artikel, halaman, revisi. **Alur status:** Draf → Review → Terbit.

- **Arah S1:** Alur redaksi tim kecil pada satu perangkat.
- **Arah S2:** Perancangan hak per peran penulis dan penyunting.
- **Ukuran:** Kesalahan tahap, pemahaman peran.
- **Perhatikan:** Tanpa login, siapa pun dapat memajukan status. Template tidak menerbitkan situs publik.

![Gambar 7.10 Dashboard templat CMS (data contoh bawaan, commit c335a80).](gambar/cms-dashboard.png)

*Gambar 7.10 Dashboard templat CMS (data contoh bawaan, commit c335a80).*

### 7.10 Pribadi, acara, dan utilitas

**Contoh template:** To-Do Pribadi. **Tabel:** proyek, tugas. **Alur status:** Baru → Dikerjakan → Selesai.

- **Arah S1:** Uji kebergunaan awal.
- **Arah S2:** Studi pemakaian berulang selama beberapa minggu.
- **Ukuran:** Retensi, frekuensi pakai, alasan berhenti.
- **Perhatikan:** Data hilang bila penyimpanan peramban dibersihkan; antisipasi dalam desain studi jangka panjang.

![Gambar 7.11 Dashboard templat To-Do Pribadi (data contoh bawaan, commit c335a80).](gambar/todo-pribadi-dashboard.png)

*Gambar 7.11 Dashboard templat To-Do Pribadi (data contoh bawaan, commit c335a80).*

### 7.11 Teknologi dan pemantauan

**Contoh template:** Status Page dan Insiden. **Tabel:** layanan, insiden. **Alur status:** Investigasi → Perbaikan → Selesai.

- **Arah S1:** Pencatatan insiden manual.
- **Arah S2:** Perancangan pengumpulan data otomatis lalu perbandingannya.
- **Ukuran:** Waktu pencatatan, insiden terlewat.
- **Perhatikan:** Semua data diisi manual; jangan menyebutnya pemantauan real-time.

![Gambar 7.12 Dashboard templat Status Page dan Insiden (data contoh bawaan, commit c335a80).](gambar/status-page-dashboard.png)

*Gambar 7.12 Dashboard templat Status Page dan Insiden (data contoh bawaan, commit c335a80).*

### 7.12 Membaca alur status dengan kritis

Tombol Lanjut pada kit memindahkan status ke urutan berikutnya dalam daftar alur. Pada 15 template, pilihan **Batal** berada di ujung daftar itu. Akibatnya, rekaman yang sudah berstatus akhir, misalnya Checkout atau Selesai, masih menawarkan tombol “Lanjut: Batal”. Pembatalan juga tidak tersedia sebagai cabang dari tahap awal lewat tombol tersebut. Template yang terdampak antara lain Reservasi Hotel, Rental Kendaraan, Booking Klinik, dan E-Voting (Sah → Batal).

Temuan ini berasal dari pembacaan kode, bukan uji dengan pengguna. Ia dapat menjadi bahan penelitian: rancang alur bercabang (status akhir dan pembatalan dipisahkan), lalu bandingkan kesalahan status sebelum dan sesudahnya. Sebelum mengutipnya, periksa kembali pada versi yang Anda gunakan.

### 7.13 Memilih topik dari katalog

Jangan mulai dari aplikasi yang paling menarik. Mulai dari empat pertanyaan:

1. Apakah ada pengguna nyata yang dapat diamati dan bersedia berpartisipasi?
2. Apakah masalahnya dapat diukur?
3. Apakah dapat diuji dengan data fiktif atau teranonimkan?
4. Apakah tujuan penelitian masih dapat dicapai dengan batas template?

Jika salah satu jawabannya tidak, ganti topik atau nyatakan pengembangan tambahan yang harus dibuat dan diuji.

### 7.14 Latihan

Pilih satu template di luar contoh di atas. Baca berkas data dan config.js-nya, tulis tabel dan alur statusnya, lalu temukan satu aturan domain yang belum diterapkan. Rumuskan aturan itu sebagai calon kontribusi beserta cara mengujinya.

## Bab 8. Contoh Lengkap: Rancangan Penelitian Aplikasi Antrian

Bab ini adalah **contoh rancangan**, bukan laporan penelitian yang sudah dilaksanakan. Tidak ada data hasil. Kantor, angka target, dan skenario bersifat ilustratif.

### 8.1 Judul dan pertanyaan

**Judul:** Adaptasi Alur Antrean Berbasis Template DonatJS dan Evaluasi Kebergunaannya pada Petugas Loket Tunggal.

- **RQ1.** Apakah waktu penyusunan rekap harian dengan aplikasi adaptasi berbeda dari pencatatan kertas?
- **RQ2.** Apakah jumlah kesalahan rekap berbeda antara kedua cara?
- **RQ3.** Bagaimana persepsi kebergunaan petugas menurut SUS?

**H1:** terdapat perbedaan waktu rekap antara dua kondisi. **H2:** terdapat perbedaan jumlah kesalahan rekap. RQ3 bersifat deskriptif.

### 8.2 Desain

Desain within-subject dengan dua kondisi: kertas (K) dan aplikasi (A). Separuh partisipan memulai dari K, separuh dari A. Dua set data tiket yang setara dipakai bergantian agar partisipan tidak menghafal jawaban. Jumlah partisipan ditetapkan lewat analisis daya berdasarkan ukuran efek dari studi pendahuluan.

Kriteria inklusi: orang dewasa yang pernah atau akan bertugas di loket. Kriteria eksklusi: ikut merancang adaptasi, atau sedang dinilai oleh peneliti.

### 8.3 Konfigurasi artefak

| Komponen | Status | Keterangan | Bukti |
| --- | --- | --- | --- |
| index.html | Unchanged | Kerangka halaman | \[checksum\] |
| config.js | Configured | Organisasi, layanan, status | \[commit\] |
| antrian.data.js | Replaced | Data fiktif sesuai skenario | \[commit\] |
| Kit DonatJS | Unchanged | Salinan lokal terkunci | \[checksum\] |

Status di atas adalah rencana. Setelah adaptasi, cocokkan dengan perbedaan berkas yang sebenarnya.

![Gambar 8.1 Beranda aplikasi Antrian. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/antrian-beranda.png)

*Gambar 8.1 Beranda aplikasi Antrian. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

![Gambar 8.2 Daftar tiket dengan status. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/antrian-tiket.png)

*Gambar 8.2 Daftar tiket dengan status. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

![Gambar 8.3 Dashboard Antrian. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/antrian-dashboard.png)

*Gambar 8.3 Dashboard Antrian. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

![Gambar 8.4 Rekap tiket per layanan. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/antrian-laporan.png)

*Gambar 8.4 Rekap tiket per layanan. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

### 8.4 Tugas uji

1. Daftarkan tiket baru untuk layanan tertentu.
2. Panggil tiket berikutnya.
3. Selesaikan tiket yang sedang dipanggil.
4. Temukan tiket tertentu lewat pencarian.
5. Susun rekap jumlah tiket per layanan.
6. Ekspor data ke CSV.

Tugas 1–5 dibandingkan pada kedua kondisi. Tugas 6 hanya diuji pada kondisi aplikasi.

### 8.5 Uji integritas CSV

| Kode | Masukan | Harapan |
| --- | --- | --- |
| C1 | Nama berisi koma | Tetap satu kolom setelah impor |
| C2 | Teks berisi tanda kutip ganda | Karakter utuh |
| C3 | Teks dua baris | Tetap satu rekaman |
| C4 | Huruf beraksen dan aksara non-Latin | Tidak rusak |
| C5 | Nomor berawalan nol | Nol tidak hilang di aplikasi; perilaku lembar kerja dicatat |
| C6 | Teks berawalan = | Tidak dieksekusi sebagai formula |
| C7 | Berkas dengan kolom kurang | Ada penolakan atau peringatan yang jelas |

### 8.6 Prosedur

Persetujuan, penjelasan singkat, latihan dengan durasi sama pada kedua kondisi, sesi pertama, jeda, sesi kedua, pengisian SUS, lalu wawancara singkat.

### 8.7 Rencana analisis dan format hasil

Waktu dan jumlah kesalahan dianalisis dengan uji berpasangan sesuai sebaran selisih. SUS dilaporkan sebagai median, rerata, dan simpangan baku.

| Metrik | Kertas | Aplikasi | Selisih (IK 95%) | Ukuran efek |
| --- | --- | --- | --- | --- |
| Waktu rekap (detik) | \[hasil\] | \[hasil\] | \[hasil\] | \[hasil\] |
| Kesalahan rekap | \[hasil\] | \[hasil\] | \[hasil\] | \[hasil\] |
| Skor SUS | tidak diukur | \[hasil\] | — | — |

### 8.8 Keterbatasan yang sudah dapat diduga

Studi hanya mencakup satu petugas per perangkat, tidak menguji sinkronisasi layar antrean antarperangkat, berlangsung dalam situasi simulasi, dan menilai penggunaan jangka pendek. Keterlibatan pencipta artefak sebagai penulis tetap menjadi sumber bias yang harus diungkapkan.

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

*Tabel 10.1 Modul utama kit (commit e44df62).*

| Modul kit | Peran | Baris | KB |
| --- | --- | --- | --- |
| script.js | Router | 52 | 2,1 |
| menu.js | Menu dan rute | 112 | 8,2 |
| dataset.js | Mode dataset | 22 | 1,9 |
| crud.js | Halaman daftar | 275 | 20,2 |
| hitung.js | Kolom hitung | 53 | 3,3 |
| cetak/cetak.js | Dokumen cetak | 115 | 8,6 |
| laporan.js | Laporan | 257 | 18,2 |
| beranda.js | Beranda dan dashboard | 273 | 23,9 |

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

## Bab 11. Studi Kasus Templat: dari Konfigurasi ke Pertanyaan Penelitian

Setelah membaca bab ini, pembaca diharapkan dapat (1) membaca konfigurasi sebuah templat, (2) menemukan aturan domain yang belum dinyatakan, dan (3) mengubah temuan itu menjadi rancangan uji.

Analisis pada bab ini berasal dari pembacaan `config.js` pada artefak A3 (Lampiran E, commit c335a80). Ini analisis dokumen, bukan hasil pengujian di peramban. Setiap dugaan perilaku harus diuji sebelum dikutip sebagai temuan.

### 11.1 Cara membaca templat

| Bagian konfigurasi | Pertanyaan pemeriksa |
| --- | --- |
| `appModul` | Entitas apa yang dicatat, dan status apa yang dilaluinya? |
| `appHitung` | Angka mana yang dihitung mesin? |
| `appCetak` | Dokumen apa yang keluar dari sistem? |
| `appLaporan` dan `appBeranda` | Keputusan apa yang dibantu, dan baris mana yang dihitung? |
| Yang tidak tertulis | Aturan domain apa yang tidak dinyatakan? |

Baris terakhir biasanya paling bernilai bagi peneliti.

### 11.2 Kasus 1: Kasir Toko

**Konteks.** Toko kecil dengan satu petugas perlu mencatat penjualan, mencetak struk, dan melihat omzet.

**Deklarasi.** Entitas kategori, produk, penjualan, dan item penjualan. Status penjualan: Draft, Dibayar, Selesai. Mesin menghitung nilai stok, subtotal, total, dan kembalian. Keluaran berupa struk dan nota dengan jumlah terbilang. Tersedia katalog dengan keranjang dan pembayaran Tunai atau QRIS.

**Temuan pembacaan.**

1. Transaksi dari katalog disimpan langsung berstatus Selesai, sedangkan transaksi lewat daftar melalui tiga status. Ada dua alur untuk peristiwa yang sama.
2. Indikator omzet hanya menjumlahkan status Selesai. Penjualan berstatus Dibayar tidak terhitung.
3. Konfigurasi tidak memuat pengurangan stok. Dokumentasi kit menyatakan stok otomatis di luar lingkup.
4. Berkas gambar QRIS masih kosong, dan pembayaran QRIS dikonfirmasi manual oleh kasir.

**Pertanyaan penelitian.** Seberapa sering omzet di dasbor berbeda dari uang yang diterima, akibat status yang tertinggal?

**Rancangan uji.** Berikan 20 transaksi simulasi dengan kunci jawaban. Bandingkan total uang, total struk, dan omzet dasbor. Catat penyebab setiap selisih.

![Gambar 11.1 Dashboard Kasir Toko. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/kasir-dashboard.png)

*Gambar 11.1 Dashboard Kasir Toko. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

### 11.3 Kasus 2: Keuangan dan Akuntansi

**Konteks.** Usaha kecil mencatat jurnal berpasangan.

**Deklarasi.** Entitas akun, jurnal, dan baris jurnal. Status: Draft dan Posting. Mesin menghitung total debit, total kredit, selisih, dan banyaknya baris per akun. Keluaran berupa bukti jurnal. Templat menyatakan sendiri bahwa laporan keuangan formal belum ada.

**Temuan pembacaan.**

1. Selisih ditampilkan, tetapi konfigurasi tidak memuat aturan yang melarang posting jurnal tidak seimbang.
2. Indikator "Total Jurnal" menjumlahkan debit tanpa menyaring status, sehingga Draft ikut terhitung.
3. Tidak ada deklarasi buku besar, neraca saldo, atau penutupan periode.

**Pertanyaan penelitian.** Apakah menampilkan selisih saja cukup untuk mencegah pengguna memposting jurnal yang tidak seimbang?

**Rancangan uji.** Sisipkan beberapa jurnal tidak seimbang dalam tugas entri. Ukur berapa yang tetap diposting. Bandingkan dengan versi yang mencegah posting. Versi pencegah memerlukan perluasan kit dan dicatat sebagai kontribusi peneliti.

![Gambar 11.2 Daftar jurnal; tiap jurnal contoh hanya terisi satu sisi sehingga selisihnya tidak nol. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/keuangan-akuntansi-jurnal.png)

*Gambar 11.2 Daftar jurnal; tiap jurnal contoh hanya terisi satu sisi sehingga selisihnya tidak nol. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

### 11.4 Kasus 3: Perpustakaan

**Konteks.** Perpustakaan kecil mencatat koleksi, anggota, dan sirkulasi.

**Deklarasi.** Entitas kategori, buku, anggota, peminjaman, dan item peminjaman. Status: Dipinjam dan Dikembalikan. Mesin menghitung jumlah buku per peminjaman. Keluaran berupa bukti peminjaman, rekap koleksi, dan laporan bulanan.

**Temuan pembacaan.**

1. Denda merupakan kolom isian, bukan hitungan dari tanggal jatuh tempo.
2. Indikator "Belum Kembali" menghitung semua peminjaman berstatus Dipinjam, tanpa memisahkan yang terlambat.
3. Konfigurasi tidak memuat perubahan stok saat buku dipinjam atau dikembalikan.

**Pertanyaan penelitian.** Berapa galat yang timbul bila petugas menghitung denda dan ketersediaan buku secara manual?

**Rancangan uji.** Sediakan skenario peminjaman dengan tanggal dan aturan denda tertulis. Ukur ketepatan denda, ketepatan jawaban "apakah buku tersedia", dan waktu penyelesaian.

![Gambar 11.3 Daftar peminjaman Perpustakaan. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.](gambar/perpustakaan-sirkulasi.png)

*Gambar 11.3 Daftar peminjaman Perpustakaan. Sumber: tangkapan layar dari salinan lokal donatjs-app (commit c335a80) dan donatjs-kit (commit e44df62), data contoh bawaan.*

### 11.5 Analisis lintas kasus

| Aspek | Kasir | Keuangan | Perpustakaan |
| --- | --- | --- | --- |
| Alur status | 3 tahap | 2 tahap | 2 tahap |
| Hitungan mesin | Perkalian, jumlah, selisih | Jumlah, selisih, cacah | Jumlah |
| Efek antartabel | Stok tidak berubah | Saldo akun tidak dideklarasikan | Stok tidak berubah |
| Aturan validasi domain | Tidak dideklarasikan | Tidak dideklarasikan | Tidak dideklarasikan |

Pola yang muncul: templat menyatakan **apa yang dicatat** dengan ringkas, tetapi **aturan yang harus dipatuhi** belum dapat dinyatakan lewat konfigurasi. Ini dugaan dari tiga kasus yang dipilih secara sengaja, sehingga belum dapat digeneralisasi ke 127 templat.

Dugaan tersebut menghasilkan satu agenda rekayasa dan penelitian: merancang aturan deklaratif, misalnya syarat sebelum status berubah dan efek terhadap tabel lain, lalu menguji apakah galat turun tanpa membuat konfigurasi terlalu sulit dibaca.

*Tabel 11.1 Ukuran template studi kasus (commit c335a80).*

| Template | Berkas yang diukur | Total (KB) |
| --- | --- | --- |
| antrian | index.html, config.js, data | 14,8 |
| kasir | index.html, config.js, data | 16,4 |
| keuangan-akuntansi | index.html, config.js, data | 15,0 |
| perpustakaan | index.html, config.js, data | 15,9 |

### 11.6 Latihan

Pilih satu templat lain. Isi tabel pada 11.1, tulis tiga temuan pembacaan, buktikan satu temuan lewat pengujian di peramban, lalu laporkan apakah dugaan awal Anda benar.

## Bab 12. Dari Proposal ke Laporan Akhir

Bab ini menurunkan contoh Antrian pada Bab 8 menjadi kerangka tulisan yang lengkap. Semua angka, kantor, dan kutipan wawancara di bab ini bersifat ilustratif. Ikuti pedoman program studi bila susunan yang diminta berbeda.

### 12.1 Sebelum menulis: tiga lembar kerja

Penulisan yang tersendat biasanya bukan soal kalimat, melainkan keputusan yang belum dibuat. Siapkan tiga lembar sebelum membuka berkas naskah. Lembar pertama berisi masalah: siapa yang mengalami, kapan terjadi, dan bukti apa yang sudah ada. Lembar kedua berisi artefak: templat asal, commit, berkas yang akan diubah, dan bagian yang dibiarkan. Lembar ketiga berisi bukti: setiap klaim yang ingin ditulis beserta data yang dapat membantahnya.

| Lembar | Pertanyaan kunci | Contoh isian | Tanda belum siap |
| --- | --- | --- | --- |
| Masalah | Apa yang terjadi sekarang? | Rekap tiket disusun ulang dari kertas tiap sore | Hanya berbunyi “belum ada aplikasi” |
| Artefak | Apa yang dipakai ulang? | Templat antrian, commit dicatat | Versi ditulis “terbaru” |
| Bukti | Apa yang dapat membantah klaim? | Waktu rekap aplikasi ternyata tidak lebih singkat | Tidak ada hasil yang mungkin gagal |

Kolom terakhir adalah alat uji paling cepat. Bila tidak ada hasil yang dapat membuat klaim Anda salah, rancangan itu belum menguji apa pun.

### 12.2 Pendahuluan

Susun pendahuluan sebagai empat gerak. Gerak pertama menggambarkan keadaan yang dapat diamati. Gerak kedua menunjukkan akibatnya bagi pekerjaan orang tertentu. Gerak ketiga menyatakan apa yang belum diketahui. Gerak keempat menyebut apa yang dilakukan penelitian ini beserta batasnya.

Contoh paragraf ilustratif: “Petugas loket di Kantor Contoh mencatat nomor antrean pada buku. Pada akhir hari, petugas menyalin catatan itu menjadi rekap per layanan. Penyalinan membuka peluang salah hitung, tetapi besarnya belum pernah diukur di kantor tersebut. Penelitian ini mengadaptasi templat antrean DonatJS untuk satu loket dan membandingkan waktu serta kesalahan rekapnya dengan pencatatan kertas.”

Perhatikan yang tidak ada dalam paragraf itu. Tidak ada pernyataan bahwa semua kantor mengalami hal serupa. Tidak ada janji bahwa aplikasi pasti lebih baik. Tidak ada kebaruan yang diklaim atas kerangka program.

### 12.3 Tinjauan pustaka

Tinjauan pustaka bukan daftar ringkasan sumber satu per satu. Susun menurut pertanyaan: apa yang sudah diketahui tentang pencatatan antrean, bagaimana kebergunaan diukur, dan bagaimana artefak rekayasa dinilai. Untuk tiap sumber, catat konteks, ukuran sampel, ukuran yang dipakai, dan keterbatasan yang diakui penulisnya.

| Kolom matriks sintesis | Isi |
| --- | --- |
| Sumber | Penulis, tahun, DOI yang sudah dicek di laman penerbit |
| Konteks | Organisasi, pengguna, perangkat |
| Metode | Desain dan instrumen |
| Temuan | Ditulis dengan kalimat sendiri |
| Batas | Yang diakui penulis dan yang Anda lihat |
| Hubungan | Mendukung, berbeda, atau tidak menjawab pertanyaan Anda |

Jangan menyalin daftar pustaka dari naskah lain tanpa membuka sumbernya. Rujukan yang diusulkan alat AI wajib diperiksa keberadaannya, judulnya, dan isinya.

### 12.4 Metode

Metode yang baik memungkinkan orang lain mengulang pekerjaan tanpa bertanya kepada penulis. Tulis desain, partisipan, bahan, tugas, ukuran, prosedur, rencana analisis, dan etika. Pada penelitian artefak, bahan mencakup identitas templat, commit kit, daftar perubahan, data contoh, peramban, dan perangkat.

Kalimat yang lemah: “Sistem diuji dengan black box dan hasilnya baik.” Kalimat yang dapat diperiksa: “Delapan tugas dijalankan pada salinan lokal; tiap tugas memiliki langkah, data masukan, hasil yang diharapkan, dan hasil teramati, yang dilampirkan pada paket replikasi.” Angka delapan di sini hanya contoh.

### 12.5 Hasil

Hasil melaporkan apa yang teramati, termasuk yang tidak sesuai harapan. Urutkan menurut pertanyaan penelitian, bukan menurut menu aplikasi. Tangkapan layar membantu menjelaskan alur, tetapi bukan hasil evaluasi. Gambar menunjukkan bahwa halaman tampil pada satu kondisi; gambar tidak menunjukkan bahwa pengguna mampu memakainya.

| Jenis temuan | Disajikan sebagai | Jangan |
| --- | --- | --- |
| Fungsi | Tabel kasus uji dan status | Hanya menulis “semua berhasil” |
| Waktu dan kesalahan | Data per partisipan dan ringkasan | Hanya rata-rata |
| Persepsi | Skor per butir dan total | Mengubah skor menjadi persen kepuasan |
| Pengamatan | Catatan berkode dengan contoh | Memilih komentar yang memuji saja |

### 12.6 Pembahasan

Pembahasan menjawab mengapa hasil itu mungkin muncul dan seberapa jauh ia berlaku. Pisahkan tiga sumber penjelasan: rancangan templat yang diwarisi, adaptasi yang Anda buat, dan kondisi pengujian. Bila peserta lebih cepat karena tombol Lanjut, itu mungkin sifat kit. Bila peserta keliru karena istilah layanan, itu mungkin akibat konfigurasi Anda. Bila sesi kedua lebih cepat, urutan kondisi perlu dicurigai.

### 12.7 Kesimpulan dan saran

Kesimpulan menjawab setiap pertanyaan penelitian dengan satu atau dua kalimat dan tidak memperkenalkan data baru. Saran harus lahir dari temuan. Saran “tambahkan server” hanya layak bila penelitian menunjukkan kebutuhan berbagi data antarperangkat.

### 12.8 Abstrak dan judul akhir

Tulis abstrak paling akhir. Isinya konteks satu kalimat, tujuan, artefak dan versinya, metode, hasil utama dengan angka, dan batas utama. Cocokkan kembali judul: setiap kata kunci di judul harus memiliki pasangan di metode dan hasil. Kata “efektivitas” menuntut perbandingan; kata “keamanan” menuntut model ancaman dan pengujian.

### 12.9 Latihan

Isi tiga lembar kerja pada 12.1 untuk satu templat pilihan. Minta rekan mencari satu klaim yang tidak mungkin terbantah, lalu tulis ulang klaim tersebut.

## Bab 13. Analisis Data: Contoh Hitung dari Awal

Seluruh data pada bab ini **rekaan untuk latihan**. Tidak ada partisipan yang diuji. Tujuannya menunjukkan cara menghitung dan cara melaporkan, bukan menunjukkan keunggulan aplikasi.

### 13.1 Data berpasangan

Delapan partisipan fiktif menyusun rekap dengan dua cara. Waktu dicatat dalam detik. Selisih dihitung sebagai kertas dikurangi aplikasi, sehingga nilai positif berarti aplikasi lebih singkat.

| Partisipan | Kertas (detik) | Aplikasi (detik) | Selisih |
| --- | --- | --- | --- |
| P1 | 612 | 431 | 181 |
| P2 | 548 | 405 | 143 |
| P3 | 655 | 512 | 143 |
| P4 | 590 | 398 | 192 |
| P5 | 701 | 489 | 212 |
| P6 | 520 | 455 | 65 |
| P7 | 634 | 420 | 214 |
| P8 | 578 | 441 | 137 |
| Rata-rata | 604,8 | 443,9 | 160,9 |
| Simpangan baku | 58,6 | 39,9 | 49,6 |

Rata-rata selisih 160,9 detik dengan simpangan baku 49,6 detik. Galat baku = 49,6 / √8 = 17,5. Dengan nilai kritis t dua sisi 2,365 pada derajat bebas 7, selang kepercayaan 95% adalah 119,4 sampai 202,3 detik. Statistik t = 9,18 dan d_z = 3,24. Angka sebesar ini lazim pada data rekaan yang rapi; data lapangan biasanya lebih bervariasi.

### 13.2 Membaca ukuran efek

Rata-rata selisih memberi besaran dalam satuan yang dipahami petugas. Ukuran efek berpasangan d_z membagi rata-rata selisih dengan simpangan baku selisih, sehingga berguna untuk perencanaan sampel tetapi tidak menggantikan satuan asli. Selang kepercayaan menunjukkan rentang nilai yang masih sejalan dengan data di bawah asumsi model. Dengan sampel sekecil ini, periksa setiap pasangan dan jangan bersandar pada uji normalitas.

Sebelum memakai uji t berpasangan, periksa sebaran selisih. Bila sangat miring atau ada nilai ekstrem, pertimbangkan uji peringkat bertanda Wilcoxon. Keputusan itu ditulis dalam rencana analisis sebelum data dilihat.

![Gambar 13.1 Waktu rekap per partisipan (data rekaan).](gambar/grafik-waktu.png)

### 13.3 Kesalahan rekap

Jumlah kesalahan adalah data hitung dengan banyak nilai nol. Rata-rata saja dapat menyesatkan, karena satu partisipan dapat menyumbang hampir semua kesalahan. Laporkan sebaran per partisipan dan jenis kesalahannya.

| Partisipan | Kertas | Aplikasi |
| --- | --- | --- |
| P1 | 2 | 0 |
| P2 | 0 | 0 |
| P3 | 1 | 1 |
| P4 | 3 | 0 |
| P5 | 0 | 0 |
| P6 | 1 | 0 |
| P7 | 0 | 0 |
| P8 | 2 | 1 |
| Jumlah | 9 | 2 |

Kategori kesalahan perlu didefinisikan sebelum pengumpulan data. Salah jumlah berbeda dari tiket terlewat, dan keduanya menunjuk pada perbaikan yang berbeda.

### 13.4 Skor SUS per responden

Untuk butir ganjil, kurangi jawaban dengan 1. Untuk butir genap, kurangkan jawaban dari 5. Jumlahkan sepuluh kontribusi lalu kalikan 2,5.

| Responden | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | Skor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | 4 | 2 | 4 | 1 | 4 | 2 | 5 | 2 | 4 | 2 | 80,0 |
| P2 | 3 | 2 | 4 | 2 | 4 | 3 | 4 | 2 | 3 | 3 | 65,0 |
| P3 | 5 | 1 | 5 | 1 | 4 | 1 | 5 | 1 | 5 | 2 | 95,0 |
| P4 | 3 | 3 | 3 | 2 | 3 | 3 | 4 | 3 | 3 | 2 | 57,5 |

Empat responden rekaan memperoleh rata-rata 74,4 dengan rentang 57,5 sampai 95,0. Rentang itu sama pentingnya dengan rata-rata, karena menunjukkan pengalaman yang tidak seragam.

Skor SUS bukan persentase. Skor itu juga tidak menjelaskan mengapa suatu nilai muncul, sehingga perlu dibaca bersama catatan pengamatan.

### 13.5 Analisis catatan kualitatif

Baca seluruh catatan, beri kode pada potongan yang bermakna, lalu kelompokkan kode menjadi tema. Simpan buku kode yang memuat definisi, contoh masuk, dan contoh keluar. Kutipan di bawah ini rekaan.

| Kutipan | Kode | Tema | Tindak lanjut |
| --- | --- | --- | --- |
| “Saya tidak tahu tiket itu sudah dipanggil.” | Status tidak terlihat | Umpan balik | Perjelas warna dan teks status |
| “Layanan khusus itu yang mana?” | Istilah layanan | Konfigurasi | Ganti nama layanan bersama petugas |
| “Kalau laptop mati, datanya ke mana?” | Cemas kehilangan | Kepercayaan | Jelaskan penyimpanan lokal dan cadangan |
| “Saya cari tombol cetak dulu.” | Letak aksi | Navigasi | Amati ulang pada tugas cetak |

### 13.6 Kalimat hasil yang dapat dipertanggungjawabkan

Sebut ukuran sampel, satuan, arah selisih, besaran, ketidakpastian, dan konteks. Hindari kata “terbukti”. Contoh: “Pada delapan partisipan dan data tiket simulasi, rekap dengan aplikasi rata-rata lebih singkat daripada kertas; hasil ini belum menggambarkan jam layanan sebenarnya.”

### 13.7 Latihan

Ubah waktu aplikasi partisipan P3 menjadi 400 detik. Hitung ulang rata-rata selisih, simpangan baku, dan d_z. Jelaskan apakah kesimpulan deskriptif berubah dan mengapa data itu tidak boleh dibuang tanpa alasan yang ditetapkan sebelumnya.

## Bab 14. Pengelolaan Data dan Paket Replikasi

### 14.1 Data penelitian bukan data aplikasi

Data di dalam aplikasi, data hasil pengukuran, dan data identitas partisipan adalah tiga hal berbeda. Simpan terpisah. Kode partisipan menghubungkan lembar observasi dengan kuesioner, sedangkan daftar yang memasangkan kode dengan nama disimpan di tempat lain dengan akses terbatas dan dihapus sesuai persetujuan.

### 14.2 Kamus data

Tulis kamus data sebelum sesi pertama. Kamus mencegah satuan tertukar dan membuat analisis dapat diulang.

| Variabel | Tipe | Satuan atau nilai | Aturan |
| --- | --- | --- | --- |
| pid | teks | P1, P2, dan seterusnya | Tidak memuat nama |
| kondisi | kategori | K (kertas), A (aplikasi) | Satu baris per kondisi |
| urutan | kategori | KA atau AK | Ditetapkan sebelum sesi |
| set_data | kategori | S1 atau S2 | Dicatat untuk tiap kondisi |
| waktu_detik | bilangan | detik | Mulai saat instruksi selesai dibacakan |
| salah | bilangan bulat | jumlah | Mengikuti definisi penskoran |
| sus_1 sampai sus_10 | bilangan bulat | 1 sampai 5 | Kosong ditulis kosong, bukan nol |
| catatan | teks | bebas | Disamarkan sebelum dibagikan |

### 14.3 Nama berkas dan versi

Gunakan pola tanggal, isi, dan versi, misalnya `2027-03-04_observasi_v01.csv`. Jangan menimpa data mentah. Pembersihan menghasilkan berkas baru disertai skrip atau catatan langkah. Nama seperti “final_fix_baru” tidak memberi tahu urutan apa pun.

### 14.4 Mengunci artefak

Catat commit aplikasi dan kit, lalu hitung sidik berkas yang benar-benar dipakai.

```bash
git -C donatjs-app rev-parse HEAD
git -C donatjs-kit rev-parse HEAD
sha256sum antrian/index.html antrian/config.js antrian/antrian.data.js
```

Templat di repositori memuat kit dari alamat daring. Selama alamat itu dipakai, tampilan dan perilaku dapat berubah antara dua sesi. Untuk penelitian, simpan salinan kit dan arahkan tautan ke salinan tersebut, lalu catat perubahan itu sebagai adaptasi.

### 14.5 Isi minimum paket replikasi

| Berkas | Isi | Boleh publik? |
| --- | --- | --- |
| README | Tujuan, cara menjalankan, daftar berkas | Ya |
| Sumber artefak | Salinan dengan commit dan lisensi | Ya, sesuai lisensi |
| Data contoh | Data fiktif sesuai skenario | Ya |
| Instrumen | Tugas, lembar observasi, kuesioner | Ya, bila haknya memungkinkan |
| Data hasil | Tanpa identitas | Sesuai persetujuan |
| Skrip analisis | Menghasilkan angka di naskah | Ya |
| Penyimpangan | Perubahan dari rencana dan alasannya | Ya |

### 14.6 Privasi dan penyimpanan lokal

Penyimpanan di peramban bukan perlindungan. Orang yang memakai profil peramban yang sama dapat membuka datanya. Jangan memasukkan data pribadi asli ke templat untuk uji. Hapus data situs setelah sesi, atau gunakan profil peramban khusus. Ekspor CSV adalah salinan baru yang juga harus dijaga.

### 14.7 Uji kloning bersih

Minta orang lain mengikuti README pada komputer yang belum pernah memuat proyek. Catat setiap pertanyaan yang muncul; tiap pertanyaan adalah petunjuk yang hilang. Laporkan hasil uji ini sebagai uji dokumentasi, bukan bukti keandalan aplikasi.

### 14.8 Latihan

Buat kamus data untuk studi Perpustakaan pada 11.4. Tentukan variabel yang mengidentifikasi orang, lalu jelaskan cara memisahkannya.

## Bab 15. Sidang, Tinjauan Sejawat, dan Revisi

### 15.1 Membaca komentar

Kelompokkan komentar menjadi kesalahan faktual, kekurangan bukti, ketidakjelasan tulisan, dan perbedaan pilihan. Jawab setiap butir. Perubahan yang tidak dapat dilakukan tetap dijawab dengan alasan dan pernyataan batas.

### 15.2 Pertanyaan yang sering muncul

| Pertanyaan penguji | Yang perlu ditunjukkan | Jawaban yang dihindari |
| --- | --- | --- |
| Apa kontribusi Anda bila templatnya sudah jadi? | Matriks perubahan dan temuan evaluasi | “Saya membuat seluruh sistem” |
| Mengapa tidak memakai server? | Batasan masalah dan kebutuhan pengguna | “Server tidak penting” |
| Apakah datanya aman? | Ruang lingkup, data fiktif, ancaman yang diketahui | “Aman karena offline” |
| Mengapa partisipannya sedikit? | Tujuan studi dan batas generalisasi | “Lima orang selalu cukup” |
| Apakah bisa dipakai kantor lain? | Kondisi serupa dan yang berbeda | “Bisa untuk semua” |
| Bagaimana mengulang penelitian ini? | Commit, paket replikasi, prosedur | “Tinggal buka situsnya” |

### 15.3 Surat tanggapan

Gunakan tabel tiga kolom agar peninjau mudah menelusuri.

| Komentar | Tanggapan | Letak perubahan |
| --- | --- | --- |
| Versi artefak tidak disebut | Ditambahkan commit aplikasi dan kit | Metode, subbab artefak |
| Klaim efisiensi terlalu luas | Dibatasi pada tugas rekap simulasi | Abstrak dan kesimpulan |
| Ancaman urutan belum dibahas | Ditambahkan penyeimbangan urutan dan batasnya | Ancaman validitas |
| Usul pengujian lapangan | Belum dilakukan; dinyatakan sebagai penelitian lanjutan | Saran |

### 15.4 Memilih tujuan publikasi

Baca cakupan jurnal, contoh artikel terbaru, ketentuan etika, biaya, dan kebijakan data. Periksa indeksasi pada sumber resmi, bukan pada spanduk di laman jurnal. Waspadai janji terbit sangat cepat tanpa proses tinjauan yang jelas. Kirim satu naskah ke satu jurnal pada satu waktu.

### 15.5 Daftar periksa per bagian

| Bagian | Periksa |
| --- | --- |
| Judul | Setiap klaim punya metode |
| Abstrak | Angka sama dengan hasil |
| Pendahuluan | Celah dinyatakan tanpa merendahkan karya lain |
| Metode | Versi artefak dan prosedur lengkap |
| Hasil | Kegagalan dan data hilang dilaporkan |
| Pembahasan | Sebab diwarisi, diadaptasi, atau kondisi uji dibedakan |
| Kesimpulan | Tidak ada data baru |
| Pernyataan | Konflik kepentingan, bantuan AI, ketersediaan data |

### 15.6 Latihan

Tulis tiga komentar terberat yang mungkin diberikan pada rancangan Anda, lalu buat surat tanggapannya. Perbaiki rancangan bila jawaban Anda hanya berupa janji.

## Lampiran A. CITATION.cff, Matriks Modifikasi, dan CHANGELOG Riset

### A.1 Kerangka CITATION.cff

```yaml
cff-version: 1.2.0
message: "Jika menggunakan artefak ini, mohon sitasi sebagai berikut."
title: "[Judul artefak studi]"
type: software
version: "[x.y.z]"
date-released: "[YYYY-MM-DD]"
authors:
  - family-names: "[Nama belakang]"
    given-names: "[Nama depan]"
    orcid: "https://orcid.org/[ORCID]"
license: "[pengenal SPDX; hapus baris ini bila lisensi khusus]"
doi: "[DOI versi]"
repository-code: "[URL]"
references:
  - type: software
    title: "DonatJS Kit"
    version: "[versi yang diuji]"
    authors:
      - family-names: "Sismadi"
        given-names: "Wawan"
```

Ganti semua isian dalam kurung siku sebelum dipakai, lalu validasi berkasnya.

### A.2 Matriks modifikasi

| Komponen | Status (Unchanged / Configured / Extended / Replaced) | Alasan | Bukti (commit, tag, uji) |
| --- | --- | --- | --- |
| index.html |  |  |  |
| config.js |  |  |  |
| Skema data |  |  |  |
| Modul cetak |  |  |  |
| Modul CSV |  |  |  |
| Kit |  |  |  |

### A.3 CHANGELOG riset

```text
[versi] - [tanggal]
Ditambahkan : ...
Diubah      : ...
Dihapus     : ...
Dampak pada data studi : tidak ada / ulangi pengujian
```

## Lampiran B. Daftar Periksa Pra-Submit

**Artefak**

- ☐ Versi template dan kit terkunci (tag, rilis, atau DOI) dan sama dengan yang disitasi.
- ☐ Salinan kit dan checksum tersedia.
- ☐ Matriks modifikasi cocok dengan perbedaan berkas sebenarnya.

**Klaim**

- ☐ Judul selaras dengan porsi modifikasi dan kedalaman uji.
- ☐ Tidak ada klaim aman, offline, terintegrasi, atau patuh regulasi tanpa bukti.
- ☐ Batas tanpa backend tertulis di metode dan keterbatasan.

**Etika**

- ☐ Peran pembimbing, pencipta artefak, dan mahasiswa tercatat.
- ☐ Kepentingan komersial diungkapkan.
- ☐ Persetujuan responden dan perlindungan data beres.
- ☐ Penggunaan AI diungkapkan sesuai kebijakan.

**Metadata**

- ☐ ORCID, arsip, dan naskah saling merujuk tanpa konflik versi.
- ☐ Semua rujukan sudah dibuka dan dicocokkan dengan sumber asli.

## Lampiran C. Katalog 127 Template

Nama sesuai laman app.donat.id (diakses 27 Desember 2026), dengan sedikit penyingkatan. Pengelompokan oleh penulis. Kata “Pencatat” menandakan aplikasi hanya mencatat, tanpa otomasi atau integrasi.

**1. Operasional harian dan jasa (1–9).** Kasir Toko; Antrian; Parkir; Perpustakaan; Laundry; Booking Lapangan Olahraga; Arisan dan Tabungan Kelompok; Helpdesk dan Ticketing; Bengkel dan Servis Kendaraan.

**2. Niaga dan perdagangan (10–21).** E-commerce; Food Delivery; Lelang Online; Logistik dan Pengiriman; Loyalty, Poin dan Kupon; Manajemen Franchise; Manajemen Gudang (WMS); Marketplace; Print on Demand; Real Estate dan Listing Properti; Affiliate dan Referral; Donasi dan Crowdfunding.

**3. Keuangan (22–30).** Investasi (Pencatatan Portofolio); Invoice dan Billing; Keuangan dan Akuntansi; Koperasi dan Simpan Pinjam; Langganan Digital; Pajak Online (Pencatat); Zakat, Infaq dan Wakaf; e-Budgeting; e-Faktur dan Pelaporan Pajak (Pencatat).

**4. Pemesanan, jadwal, dan perjalanan (31–42).** Booking Klinik dan Janji Medis; Kalender dan Penjadwalan; Layanan Rumah Tangga On-Demand; Manajemen Event; Manajemen Gedung dan Fasilitas; Rental Kendaraan; Reservasi Hotel; Reservasi Restoran; Salon dan Spa Booking; Tiket; Transportasi Publik; Wisata, Tour dan Travel Booking.

**5. Pendidikan dan riset (43–56).** CBT dan Ujian Online; Language Learning dan Flashcards; Manajemen Beasiswa; Manajemen Sekolah; Marketplace Tutor dan Les Privat; Peer Review dan Manajemen Konferensi; Penelitian dan PkM; Penerimaan Mahasiswa Baru; Pengecekan Plagiarisme; Penitipan Anak; Pesantren dan TPQ; Portal Alumni; Repository Institusi dan Jurnal; Research Data Management.

**6. Pemerintahan dan administrasi (57–67).** CRM; E-Government dan SPBE; Manajemen Dokumen dan Arsip; Manajemen Kebencanaan; Manajemen Legal dan Kasus; Manajemen Proyek; Vendor dan Procurement; Pengaduan Masyarakat; Perizinan Online; Persuratan dan Naskah Dinas; e-Procurement dan LPSE (Pencatat).

**7. Kesehatan, SDM, dan sosial (68–86).** Asuransi Online; Donor Darah; HRM dan Payroll; Kepegawaian ASN dan e-Kinerja; Kependudukan; Klinik Hewan; Konseling Online; LIMS; Laboratorium dan Radiologi; Manajemen Apotek; Manajemen Bansos; Manajemen Komunitas; Masjid dan Rumah Ibadah; Organisasi dan Keanggotaan; Panti dan Yayasan; Manajemen Relawan; Uji Klinis (Pencatat); Portal Desa dan Smart Village; Rekam Medis Elektronik (Pencatat).

**8. Aset, industri, dan lingkungan (87–97).** Fleet Management; Kehutanan dan Lingkungan; Kontraktor dan RAB; Manajemen Aset; Manajemen Energi; Manajemen Industri (MES); Kos dan Sewa Properti; Manajemen Perikanan; Sampah dan Lingkungan; Peternakan dan Pertanian; Tambang dan Energi.

**9. Komunikasi, konten, dan media (98–107).** Alat Kolaborasi Tim; Blog dan Publishing; CMS; Email Marketing dan Newsletter; Forum Diskusi; Job Portal dan Rekrutmen; Review dan Rating; Social Media Scheduler; Website Builder; Wiki dan Knowledge Base.

**10. Pribadi, acara, dan utilitas (108–119).** Manajemen Hobi dan Koleksi; Manajemen Pemilu; Polling dan E-Voting Organisasi; Survey dan Form Builder; Wedding dan Event Planner; BI dan Dashboard; Fitness Tracker; Konverter File (Pencatat); Note-taking; Resep dan Meal Planner; To-Do Pribadi; Travel Planner.

**11. Teknologi dan pemantauan (120–127).** API Gateway dan Developer Portal (Dokumentasi); Chatbot Builder; Cloud Storage (Katalog); DevOps Dashboard (Pencatat); IoT Dashboard dan Smart Home (Pencatat); Monitoring dan Analytics (Pencatat); Smart City Dashboard; Status Page dan Incident Management.

## Lampiran D. Instrumen Contoh untuk Studi Antrian

Instrumen ini melengkapi rancangan pada Bab 8. Sesuaikan dengan ketentuan komite etik dan program studi, lalu uji coba sebelum dipakai.

### D.1 Lembar persetujuan

**Judul penelitian:** [judul]
**Peneliti dan kontak:** [nama, institusi, surel]

Saya telah mendapat penjelasan bahwa:

- tujuan penelitian adalah membandingkan pencatatan antrean di kertas dan di aplikasi;
- sesi berlangsung sekitar [durasi] menit dan memakai data fiktif;
- yang dicatat adalah waktu, kesalahan, jawaban kuesioner, dan wawancara singkat;
- yang dinilai adalah aplikasi dan cara kerja, bukan kemampuan saya;
- keikutsertaan bersifat sukarela, dan saya dapat berhenti kapan saja tanpa sanksi;
- data disimpan dengan kode, diakses oleh [siapa], dan dihapus pada [kapan];
- kepentingan peneliti: [ungkapkan hubungan dengan pembuat atau penjual artefak].

☐ Saya bersedia ikut. ☐ Saya mengizinkan suara saya direkam.

Kode partisipan: ____ Tanggal: ____ Tanda tangan: ____

Simpan lembar bertanda tangan terpisah dari data penelitian.

### D.2 Naskah pembuka fasilitator

"Terima kasih sudah bersedia. Kami menguji aplikasi dan cara kerjanya, bukan Anda. Jika ada yang membingungkan, itu informasi yang kami cari. Selama tugas berlangsung saya tidak akan memberi petunjuk. Silakan katakan jika ingin berhenti."

### D.3 Lembar observasi

Kode: ____ Urutan: K-A / A-K Set data: 1 / 2

| Tugas | Kondisi | Waktu (detik) | Selesai benar | Jumlah kesalahan | Dibantu | Catatan |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Daftarkan tiket | | | | | | |
| 2. Panggil berikutnya | | | | | | |
| 3. Selesaikan tiket | | | | | | |
| 4. Cari tiket | | | | | | |
| 5. Rekap per layanan | | | | | | |
| 6. Ekspor CSV (aplikasi saja) | A | | | | | |

### D.4 Definisi penskoran

| Istilah | Definisi kerja |
| --- | --- |
| Selesai benar | Hasil akhir sama dengan kunci jawaban, tanpa bantuan |
| Kesalahan | Data salah, terlewat, atau tercatat ganda pada hasil akhir |
| Dibantu | Fasilitator memberi petunjuk; tugas tidak dihitung selesai mandiri |
| Waktu | Dari instruksi selesai dibaca sampai partisipan menyatakan selesai |

### D.5 Panduan wawancara singkat

1. Bagian mana yang paling mudah, dan mengapa?
2. Kapan Anda ragu atau bingung?
3. Apa yang hilang dibandingkan cara kertas?
4. Dalam keadaan apa Anda tidak mau memakai aplikasi ini?
5. Apa lagi yang perlu kami ketahui?

### D.6 Kuesioner kebergunaan

Gunakan sepuluh butir SUS dari terjemahan Indonesia yang telah diuji validitasnya, dan cantumkan sumbernya. Penskoran dijelaskan pada Bab 5.2.

### D.7 Pemeriksaan sebelum setiap sesi

- ☐ Data aplikasi dikembalikan ke kondisi awal.
- ☐ Versi kit dan template sama dengan yang dikunci.
- ☐ Set data dan urutan kondisi sesuai daftar acak.
- ☐ Perangkat, peramban, dan pencatat waktu siap.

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

## Lampiran F. Profil 127 Templat

Profil berikut diekstrak otomatis dari config.js dan berkas data tiap templat pada repositori donatjs-app, commit c335a80. Isinya menggambarkan apa yang dideklarasikan, bukan apa yang sudah diuji. Butir yang tidak muncul berarti tidak ditemukan pada kunci konfigurasi yang dibaca. Angka 2 record per tabel pada data contoh tidak mewakili pemakaian nyata.

### F.1 Affiliate dan Referral

**Folder:** affiliate-referral. Program afiliasi, afiliator, dan komisi klik atau penjualan.

| Tabel | Kolom |
| --- | --- |
| program | kode, nama, status |
| afiliator | kode, nama, program_id, telepon, alamat, status |
| komisi | nomor, tgl, nama, afiliator_id, jenis, komisi, status |

- **Alur status:** Komisi: Menunggu → Dibayar

- **Kolom hitung:** Komisi = jumlah baris pada komisi.

- **Dokumen cetak:** Bukti Komisi.

- **Laporan:** Komisi per Bulan, Rekap Komisi per Afiliator.

### F.2 Antrian

**Folder:** antrian. Aplikasi antrian sederhana: layanan, loket, tiket beralur status, laporan, dan dashboard dari satu dataset.

| Tabel | Kolom |
| --- | --- |
| layanan | kode, nama, awalan, status |
| loket | kode, nama, layanan_id, status |
| tiket | nomor, tgl, layanan_id, loket_id, nama, status |

- **Alur status:** Tiket Antrian: Menunggu → Dipanggil → Selesai

- **Kolom hitung:** Tiket = jumlah baris pada tiket; Dilayani = jumlah baris pada tiket.

- **Dokumen cetak:** Tiket Antrian.

- **Laporan:** Rekap Tiket per Layanan, Tiket per Bulan.

### F.3 API Gateway dan Developer Portal (Dokumentasi)

**Folder:** api-portal. Portal dokumentasi API: kelompok API, endpoint, dan contoh. Gateway dan kunci API tidak termasuk.

| Tabel | Kolom |
| --- | --- |
| api | kode, nama, status |
| endpoint | nomor, tgl, nama, penulis, api_id, status |
| contoh | endpoint_id, tgl, oleh, isi |

- **Alur status:** Endpoint: Draf → Terbit

- **Kolom hitung:** Endpoint = jumlah baris pada endpoint.

- **Dokumen cetak:** Bukti Endpoint.

- **Laporan:** Endpoint per Bulan, Rekap Endpoint per Api.

### F.4 Manajemen Apotek

**Folder:** apotek. Daftar obat dan stok, penjualan, dan nota. Stok tidak berkurang otomatis.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| obat | kode, nama, satuan, stok, harga, status |
| penjualan | nomor, tgl, nama, pelanggan_id, status |
| penjualan_item | penjualan_id, obat_id, jumlah, harga |

- **Alur status:** Penjualan: Draft → Dibayar → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_penjualan_item pada penjualan_item; Penjualan = jumlah baris pada penjualan; Rincian penjualan = jumlah baris pada penjualan_item.

- **Dokumen cetak:** Bukti Penjualan.

- **Laporan:** Penjualan per Bulan, Rekap Penjualan per Pelanggan.

### F.5 Arisan dan Tabungan Kelompok

**Folder:** arisan. Peserta per kelompok arisan, setoran rutin, dan rekap per putaran.

| Tabel | Kolom |
| --- | --- |
| arisan | kode, nama, status |
| peserta | kode, nama, arisan_id, telepon, alamat, status |
| setoran | nomor, tgl, nama, peserta_id, jenis, nominal, status |

- **Alur status:** Setoran: Dicatat → Lunas

- **Kolom hitung:** Setoran = jumlah baris pada setoran.

- **Dokumen cetak:** Bukti Setoran.

- **Laporan:** Setoran per Bulan, Rekap Setoran per Peserta.

### F.6 Asuransi Online

**Folder:** asuransi. Produk, nasabah, polis, dan klaim berjenjang. Data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| produk | kode, nama, status |
| nasabah | kode, nama, produk_id, telepon, alamat, status |
| klaim | nomor, tgl, nama, nasabah_id, jenis, nominal, status |
| polis | nomor, tgl, nama, nasabah_id, premi, status |

- **Alur status:** Klaim: Diajukan → Verifikasi → Dibayar; Polis: Aktif → Berakhir

- **Kolom hitung:** Klaim = jumlah baris pada klaim.

- **Dokumen cetak:** Bukti Klaim, Bukti Polis.

- **Laporan:** Klaim per Bulan, Rekap Klaim per Nasabah, Polis per Bulan, Rekap Polis per Nasabah.

### F.7 Manajemen Bansos

**Folder:** bansos. Program bantuan, penerima, dan penyaluran terjadwal.

| Tabel | Kolom |
| --- | --- |
| program | kode, nama, status |
| penerima | kode, nama, program_id, telepon, alamat, status |
| penyaluran | nomor, tgl, nama, penerima_id, jenis, nominal, status |

- **Alur status:** Penyaluran: Dijadwalkan → Disalurkan

- **Kolom hitung:** Penyaluran = jumlah baris pada penyaluran.

- **Dokumen cetak:** Bukti Penyaluran.

- **Laporan:** Penyaluran per Bulan, Rekap Penyaluran per Penerima.

### F.8 Manajemen Beasiswa

**Folder:** beasiswa. Program beasiswa, pendaftar, seleksi, dan keputusan penerima.

| Tabel | Kolom |
| --- | --- |
| program | kode, nama, status |
| pendaftar | kode, nama, program_id, telepon, alamat, status |
| pengajuan | nomor, tgl, nama, pendaftar_id, jenis, skor, status |

- **Alur status:** Pengajuan: Diajukan → Seleksi → Diterima

- **Kolom hitung:** Pengajuan = jumlah baris pada pengajuan.

- **Dokumen cetak:** Bukti Pengajuan.

- **Laporan:** Pengajuan per Bulan, Rekap Pengajuan per Pendaftar.

### F.9 Bengkel dan Servis Kendaraan

**Folder:** bengkel. Order servis dengan suku cadang dan jasa, status pengerjaan, nota, dan rekap.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| sparepart | kode, nama, satuan, stok, harga, status |
| servis | nomor, tgl, nama, pelanggan_id, status |
| servis_item | servis_id, sparepart_id, jumlah, harga |

- **Alur status:** Servis: Antre → Dikerjakan → Selesai → Diambil

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_servis_item pada servis_item; Servis = jumlah baris pada servis; Rincian servis = jumlah baris pada servis_item.

- **Dokumen cetak:** Bukti Servis.

- **Laporan:** Servis per Bulan, Rekap Servis per Pelanggan.

### F.10 BI dan Dashboard Visualisasi Data

**Folder:** bi-dashboard. Sumber data dan metrik yang dicatat, divisualkan oleh dashboard kit. Impor lewat CSV; koneksi data eksternal belum ada.

| Tabel | Kolom |
| --- | --- |
| sumber | kode, nama, jenis, status |
| metrik | nomor, tgl, nama, sumber_id, nilai, status |

- **Alur status:** Metrik: Draf → Valid

- **Kolom hitung:** Metrik = jumlah baris pada metrik.

- **Dokumen cetak:** Bukti Metrik.

- **Laporan:** Metrik per Bulan, Rekap Metrik per Sumber.

### F.11 Blog dan Publishing

**Folder:** blog-publishing. Artikel per kategori dengan alur draf, review, terbit, dan komentar pembaca. SSR/SEO belum ada.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| artikel | nomor, tgl, nama, penulis, kategori_id, status |
| komentar | artikel_id, tgl, oleh, isi |

- **Alur status:** Artikel: Draf → Review → Terbit

- **Kolom hitung:** Artikel = jumlah baris pada artikel.

- **Dokumen cetak:** Bukti Artikel.

- **Laporan:** Artikel per Bulan, Rekap Artikel per Kategori.

### F.12 Booking Klinik dan Janji Medis

**Folder:** booking-klinik. Janji temu pasien dengan dokter, kehadiran, dan biaya konsultasi. Data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| dokter | kode, nama, kapasitas, tarif, status |
| pasien | kode, nama, telepon, status |
| janji | nomor, tgl, nama, pasien_id, dokter_id, sesi, tarif, status |

- **Alur status:** Janji: Terjadwal → Hadir → Selesai → Batal

- **Kolom hitung:** Biaya = sesi × tarif; Janji = jumlah baris pada janji; Janji = jumlah baris pada janji.

- **Dokumen cetak:** Bukti Janji.

- **Laporan:** Janji per Bulan, Rekap Janji per Pasien.

### F.13 Booking Lapangan Olahraga

**Folder:** booking-lapangan. Pesan lapangan per jam, check-in, hitung biaya, dan rekap pemakaian.

| Tabel | Kolom |
| --- | --- |
| lapangan | kode, nama, kapasitas, tarif, status |
| pemesan | kode, nama, telepon, status |
| booking | nomor, tgl, nama, pemesan_id, lapangan_id, jam, tarif, status |

- **Alur status:** Booking: Dipesan → Checkin → Selesai → Batal

- **Kolom hitung:** Biaya = jam × tarif; Booking = jumlah baris pada booking; Booking = jumlah baris pada booking.

- **Dokumen cetak:** Bukti Booking.

- **Laporan:** Booking per Bulan, Rekap Booking per Pemesan.

### F.14 CBT dan Ujian Online

**Folder:** cbt-ujian. Ujian, peserta, pencatatan hasil, dan nilai. Soal terenkripsi memakai modul LMS.

| Tabel | Kolom |
| --- | --- |
| ujian | kode, nama, status |
| peserta | kode, nama, ujian_id, telepon, alamat, status |
| hasil | nomor, tgl, nama, peserta_id, jenis, skor, status |

- **Alur status:** Hasil: Terdaftar → Dinilai

- **Kolom hitung:** Hasil = jumlah baris pada hasil.

- **Dokumen cetak:** Bukti Hasil.

- **Laporan:** Hasil per Bulan, Rekap Hasil per Peserta.

### F.15 Chatbot dan Customer Service Builder

**Folder:** chatbot-builder. Skenario percakapan berbasis alur dengan langkah dan jawaban. Model bahasa dan penayangan bot butuh layanan eksternal.

| Tabel | Kolom |
| --- | --- |
| topik | kode, nama, status |
| skenario | nomor, tgl, nama, penulis, topik_id, status |
| langkah | skenario_id, tgl, oleh, isi |

- **Alur status:** Skenario: Draf → Aktif

- **Kolom hitung:** Skenario = jumlah baris pada skenario.

- **Dokumen cetak:** Bukti Skenario.

- **Laporan:** Skenario per Bulan, Rekap Skenario per Topik.

### F.16 Cloud Storage dan Drive (Katalog)

**Folder:** cloud-storage. Katalog metadata berkas per folder dan pengaturan akses. Penyimpanan objek dan tautan berbagi belum ada; upload di luar lingkup kit.

| Tabel | Kolom |
| --- | --- |
| folder | kode, nama, status |
| berkas | nomor, tgl, nama, folder_id, ukuran, akses, status |

- **Alur status:** Berkas: Aktif → Arsip

- **Kolom hitung:** Berkas = jumlah baris pada berkas.

- **Laporan:** Berkas per Bulan, Rekap Berkas per Folder.

### F.17 CMS

**Folder:** cms. Artikel per seksi, revisi, dan halaman statis dengan alur draf sampai terbit.

| Tabel | Kolom |
| --- | --- |
| seksi | kode, nama, status |
| artikel | nomor, tgl, nama, penulis, seksi_id, status |
| halaman | nomor, tgl, nama, status |
| revisi | artikel_id, tgl, oleh, isi |

- **Alur status:** Artikel: Draf → Review → Terbit; Halaman: Draf → Terbit

- **Kolom hitung:** Artikel = jumlah baris pada artikel.

- **Dokumen cetak:** Bukti Artikel, Bukti Halaman.

- **Laporan:** Artikel per Bulan, Rekap Artikel per Seksi, Halaman per Bulan, Rekap Halaman per Status.

### F.18 CRM

**Folder:** crm. Peluang penjualan per segmen dengan prioritas, tahap negosiasi, dan tindak lanjut.

| Tabel | Kolom |
| --- | --- |
| segmen | kode, nama, status |
| peluang | nomor, tgl, nama, pengaju, segmen_id, prioritas, status |
| tindak_peluang | peluang_id, tgl, nama, petugas |

- **Alur status:** Peluang: Prospek → Negosiasi → Menang

- **Kolom hitung:** Peluang = jumlah baris pada peluang.

- **Dokumen cetak:** Bukti Peluang.

- **Laporan:** Peluang per Bulan, Rekap Peluang per Segmen.

### F.19 Penitipan Anak (Daycare)

**Folder:** daycare. Anak per kelas, catatan penitipan dan penjemputan, serta biaya. Data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| kelas | kode, nama, status |
| anak | kode, nama, kelas_id, telepon, alamat, status |
| kehadiran | nomor, tgl, nama, anak_id, jenis, biaya, status |

- **Alur status:** Kehadiran: Dicatat → Dibayar

- **Kolom hitung:** Kehadiran = jumlah baris pada kehadiran.

- **Dokumen cetak:** Bukti Kehadiran.

- **Laporan:** Kehadiran per Bulan, Rekap Kehadiran per Anak.

### F.20 DevOps Dashboard (Pencatat)

**Folder:** devops-dashboard. Layanan dan riwayat deploy yang dicatat manual. Integrasi API CI/CD eksternal belum ada.

| Tabel | Kolom |
| --- | --- |
| layanan | kode, nama, lingkungan, status |
| deploy | nomor, tgl, nama, layanan_id, versi, status |

- **Alur status:** Deploy: Antre → Berjalan → Sukses → Gagal

- **Kolom hitung:** Deploy = jumlah baris pada deploy.

- **Dokumen cetak:** Bukti Deploy.

- **Laporan:** Deploy per Bulan, Rekap Deploy per Layanan.

### F.21 Donasi dan Crowdfunding

**Folder:** donasi-crowdfunding. Kampanye, donatur, dan donasi masuk. Pembayaran online belum ada; donasi dicatat manual.

| Tabel | Kolom |
| --- | --- |
| kampanye | kode, nama, status |
| donatur | kode, nama, kampanye_id, telepon, alamat, status |
| donasi | nomor, tgl, nama, donatur_id, jenis, nominal, status |

- **Alur status:** Donasi: Menunggu → Diterima

- **Kolom hitung:** Donasi = jumlah baris pada donasi.

- **Dokumen cetak:** Bukti Donasi.

- **Laporan:** Donasi per Bulan, Rekap Donasi per Donatur.

### F.22 Donor Darah

**Folder:** donor-darah. Data donor per golongan darah, kegiatan donasi, dan volume terkumpul.

| Tabel | Kolom |
| --- | --- |
| golongan | kode, nama, status |
| donor | kode, nama, golongan_id, telepon, alamat, status |
| donasi | nomor, tgl, nama, donor_id, jenis, volume, status |

- **Alur status:** Donasi: Dicatat → Diperiksa

- **Kolom hitung:** Donasi = jumlah baris pada donasi.

- **Dokumen cetak:** Bukti Donasi.

- **Laporan:** Donasi per Bulan, Rekap Donasi per Donor.

### F.23 e-Budgeting

**Folder:** e-budgeting. Unit, program, anggaran berjenjang, dan realisasi belanja per anggaran.

| Tabel | Kolom |
| --- | --- |
| unit | kode, nama, status |
| program | kode, nama, status |
| anggaran | nomor, tgl, nama, unit_id, program_id, pagu, status |
| realisasi | anggaran_id, nama, jumlah, harga |

- **Alur status:** Anggaran: Draf → Diajukan → Disahkan

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_realisasi pada realisasi; Anggaran = jumlah baris pada anggaran; Anggaran = jumlah baris pada anggaran.

- **Dokumen cetak:** Bukti Anggaran.

- **Laporan:** Anggaran per Bulan, Rekap Anggaran per Unit.

### F.24 E-commerce

**Folder:** e-commerce. Katalog produk, pesanan beralur, dan nota. Pembayaran online dan SSR/SEO belum ada.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| produk | kode, nama, satuan, stok, harga, status |
| pesanan | nomor, tgl, nama, pelanggan_id, status |
| pesanan_item | pesanan_id, produk_id, jumlah, harga |

- **Alur status:** Pesanan: Baru → Dibayar → Dikirim → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pesanan_item pada pesanan_item; Pesanan = jumlah baris pada pesanan; Rincian pesanan = jumlah baris pada pesanan_item.

- **Dokumen cetak:** Bukti Pesanan.

- **Laporan:** Pesanan per Bulan, Rekap Pesanan per Pelanggan.

### F.25 e-Faktur dan Pelaporan Pajak (Pencatat)

**Folder:** e-faktur. Faktur dengan rincian dan status terbit sampai dilaporkan. PPN, pelaporan ke DJP, dan ketentuan faktur pajak tidak dihitung; wajib divalidasi pihak berwenang.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| barang | kode, nama, satuan, harga, status |
| faktur | nomor, tgl, nama, pelanggan_id, status |
| faktur_item | faktur_id, barang_id, jumlah, harga |

- **Alur status:** Faktur: Draft → Terbit → Dilaporkan

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_faktur_item pada faktur_item; Faktur = jumlah baris pada faktur; Rincian faktur = jumlah baris pada faktur_item.

- **Dokumen cetak:** Bukti Faktur.

- **Laporan:** Faktur per Bulan, Rekap Faktur per Pelanggan.

### F.26 E-Government dan SPBE (Layanan)

**Folder:** e-government. Layanan satu instansi: permohonan, prioritas, dan tindak lanjut. Integrasi lintas instansi belum ada.

| Tabel | Kolom |
| --- | --- |
| instansi | kode, nama, status |
| layanan | nomor, tgl, nama, pengaju, instansi_id, prioritas, status |
| tindak_layanan | layanan_id, tgl, nama, petugas |

- **Alur status:** Layanan: Diajukan → Diproses → Selesai

- **Kolom hitung:** Layanan = jumlah baris pada layanan.

- **Dokumen cetak:** Bukti Layanan.

- **Laporan:** Layanan per Bulan, Rekap Layanan per Instansi.

### F.27 e-Procurement dan LPSE (Pencatat)

**Folder:** e-procurement. Paket pengadaan, penyedia, dan penawaran sampai pemenang. Ketentuan regulasi pengadaan tidak dimodelkan.

| Tabel | Kolom |
| --- | --- |
| paket | kode, nama, status |
| penyedia | kode, nama, paket_id, telepon, alamat, status |
| penawaran | nomor, tgl, nama, penyedia_id, jenis, harga, status |

- **Alur status:** Penawaran: Masuk → Evaluasi → Pemenang

- **Kolom hitung:** Penawaran = jumlah baris pada penawaran.

- **Dokumen cetak:** Bukti Penawaran.

- **Laporan:** Penawaran per Bulan, Rekap Penawaran per Penyedia.

### F.28 Email Marketing dan Newsletter

**Folder:** email-marketing. Daftar kontak, kampanye, dan penerima. Pengiriman email butuh layanan eksternal; di sini hanya perencanaan.

| Tabel | Kolom |
| --- | --- |
| daftar | kode, nama, status |
| kampanye | nomor, tgl, nama, penulis, daftar_id, status |
| penerima | kampanye_id, tgl, oleh, isi |

- **Alur status:** Kampanye: Draf → Terjadwal → Terkirim

- **Kolom hitung:** Kampanye = jumlah baris pada kampanye.

- **Dokumen cetak:** Bukti Kampanye.

- **Laporan:** Kampanye per Bulan, Rekap Kampanye per Daftar.

### F.29 Fitness Tracker

**Folder:** fitness-tracker. Catat sesi latihan, durasi, dan rencana mingguan dari satu aplikasi.

| Tabel | Kolom |
| --- | --- |
| latihan | kode, nama, kategori, kalori, status |
| sesi | nomor, tgl, nama, latihan_id, durasi, status |

- **Alur status:** Sesi: Rencana → Selesai

- **Kolom hitung:** Sesi = jumlah baris pada sesi.

- **Dokumen cetak:** Bukti Sesi.

- **Laporan:** Sesi per Bulan, Rekap Sesi per Latihan.

### F.30 Language Learning dan Flashcards

**Folder:** flashcards. Deck kartu kosakata, tingkat hafalan, dan rekap belajar.

| Tabel | Kolom |
| --- | --- |
| deck | kode, nama, bahasa, status |
| kartu | nomor, tgl, nama, jawaban, deck_id, status |

- **Alur status:** Kartu: Baru → Belajar → Hafal

- **Kolom hitung:** Kartu = jumlah baris pada kartu.

- **Laporan:** Kartu per Bulan, Rekap Kartu per Deck.

### F.31 Fleet Management

**Folder:** fleet-management. Kendaraan per jenis, perjalanan, servis, dan biaya. Pelacakan GPS belum ada.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| kendaraan | kode, nama, jenis_id, lokasi, status |
| perjalanan | nomor, tgl, nama, kendaraan_id, jenis, biaya, status |

- **Alur status:** Perjalanan: Direncanakan → Berjalan → Selesai

- **Kolom hitung:** Perjalanan = jumlah baris pada perjalanan.

- **Dokumen cetak:** Bukti Perjalanan.

- **Laporan:** Perjalanan per Bulan, Rekap Perjalanan per Kendaraan.

### F.32 Food Delivery

**Folder:** food-delivery. Menu, pelanggan, dan pesanan sampai diantar. Pelacakan dan pembayaran online belum ada.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| menu | kode, nama, satuan, harga, status |
| pesanan | nomor, tgl, nama, pelanggan_id, status |
| pesanan_item | pesanan_id, menu_id, jumlah, harga |

- **Alur status:** Pesanan: Baru → Dimasak → Diantar → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pesanan_item pada pesanan_item; Pesanan = jumlah baris pada pesanan; Rincian pesanan = jumlah baris pada pesanan_item.

- **Dokumen cetak:** Bukti Pesanan.

- **Laporan:** Pesanan per Bulan, Rekap Pesanan per Pelanggan.

### F.33 Forum Diskusi

**Folder:** forum-diskusi. Topik, utas diskusi, balasan, dan moderasi sebelum tayang.

| Tabel | Kolom |
| --- | --- |
| topik | kode, nama, status |
| utas | nomor, tgl, nama, penulis, topik_id, status |
| balasan | utas_id, tgl, oleh, isi |

- **Alur status:** Utas: Draf → Moderasi → Tayang

- **Kolom hitung:** Utas = jumlah baris pada utas.

- **Dokumen cetak:** Bukti Utas.

- **Laporan:** Utas per Bulan, Rekap Utas per Topik.

### F.34 Helpdesk dan Ticketing

**Folder:** helpdesk. Terima keluhan, tetapkan prioritas, catat tindak lanjut, dan pantau tiket sampai selesai.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| tiket | nomor, tgl, nama, pengaju, kategori_id, prioritas, status |
| tindak_tiket | tiket_id, tgl, nama, petugas |

- **Alur status:** Tiket: Baru → Diproses → Selesai

- **Kolom hitung:** Tiket = jumlah baris pada tiket.

- **Dokumen cetak:** Bukti Tiket.

- **Laporan:** Tiket per Bulan, Rekap Tiket per Kategori.

### F.35 Manajemen Hobi dan Koleksi

**Folder:** hobi-koleksi. Katalog koleksi pribadi: jenis, kondisi, dan riwayat perolehan atau perawatan.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| koleksi | kode, nama, jenis_id, lokasi, status |
| perolehan | nomor, tgl, nama, koleksi_id, jenis, biaya, status |

- **Alur status:** Perolehan: Dicatat → Dipajang

- **Kolom hitung:** Perolehan = jumlah baris pada perolehan.

- **Dokumen cetak:** Bukti Perolehan.

- **Laporan:** Perolehan per Bulan, Rekap Perolehan per Koleksi.

### F.36 HRM dan Payroll

**Folder:** hrm-payroll. Pegawai per unit, penggajian, dan presensi. Aturan PPh21 dan BPJS belum dihitung.

| Tabel | Kolom |
| --- | --- |
| unit | kode, nama, status |
| pegawai | kode, nama, unit_id, telepon, alamat, status |
| gaji | nomor, tgl, nama, pegawai_id, jenis, nominal, status |
| presensi | nomor, tgl, nama, pegawai_id, jenis, status |

- **Alur status:** Gaji: Draft → Dibayar; Presensi: Dicatat → Valid

- **Kolom hitung:** Gaji = jumlah baris pada gaji.

- **Dokumen cetak:** Bukti Gaji, Bukti Presensi.

- **Laporan:** Gaji per Bulan, Rekap Gaji per Pegawai, Presensi per Bulan, Rekap Presensi per Pegawai.

### F.37 Investasi (Pencatatan Portofolio)

**Folder:** investasi-portofolio. Mencatat transaksi beli dan jual instrumen untuk memantau portofolio. Tanpa eksekusi order.

| Tabel | Kolom |
| --- | --- |
| instrumen | kode, nama, jenis, status |
| transaksi | nomor, tgl, nama, instrumen_id, jenis, jumlah, harga, status |

- **Alur status:** Transaksi: Dicatat → Final

- **Kolom hitung:** Nilai = jumlah × harga; Transaksi = jumlah baris pada transaksi.

- **Dokumen cetak:** Bukti Transaksi.

- **Laporan:** Transaksi per Bulan, Rekap Transaksi per Instrumen.

### F.38 Invoice dan Billing

**Folder:** invoice-billing. Buat invoice dengan rincian, kirim, tandai lunas, dan cetak.

| Tabel | Kolom |
| --- | --- |
| klien | kode, nama, telepon, status |
| produk | kode, nama, satuan, harga, status |
| invoice | nomor, tgl, nama, klien_id, status |
| invoice_item | invoice_id, produk_id, jumlah, harga |

- **Alur status:** Invoice: Draft → Terkirim → Lunas

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_invoice_item pada invoice_item; Invoice = jumlah baris pada invoice; Rincian invoice = jumlah baris pada invoice_item.

- **Dokumen cetak:** Bukti Invoice.

- **Laporan:** Invoice per Bulan, Rekap Invoice per Klien.

### F.39 IoT Dashboard dan Smart Home (Pencatat)

**Folder:** iot-dashboard. Perangkat dan pembacaan yang dicatat manual. Koneksi MQTT/WebSocket belum ada.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| perangkat | kode, nama, jenis_id, lokasi, status |
| pembacaan | nomor, tgl, nama, perangkat_id, jenis, biaya, status |

- **Alur status:** Pembacaan: Dicatat → Diverifikasi

- **Kolom hitung:** Pembacaan = jumlah baris pada pembacaan.

- **Dokumen cetak:** Bukti Pembacaan.

- **Laporan:** Pembacaan per Bulan, Rekap Pembacaan per Perangkat.

### F.40 Job Portal dan Rekrutmen (ATS)

**Folder:** job-portal. Lowongan, pelamar, dan tahap seleksi sampai diterima.

| Tabel | Kolom |
| --- | --- |
| lowongan | kode, nama, status |
| pelamar | kode, nama, lowongan_id, telepon, alamat, status |
| lamaran | nomor, tgl, nama, pelamar_id, jenis, skor, status |

- **Alur status:** Lamaran: Masuk → Seleksi → Diterima

- **Kolom hitung:** Lamaran = jumlah baris pada lamaran.

- **Dokumen cetak:** Bukti Lamaran.

- **Laporan:** Lamaran per Bulan, Rekap Lamaran per Pelamar.

### F.41 Kalender dan Penjadwalan

**Folder:** kalender-penjadwalan. Beberapa kalender, agenda berdurasi, dan status terjadwal sampai selesai.

| Tabel | Kolom |
| --- | --- |
| kalender | kode, nama, status |
| agenda | nomor, tgl, nama, kalender_id, lokasi, durasi, status |

- **Alur status:** Agenda: Terjadwal → Selesai → Batal

- **Kolom hitung:** Agenda = jumlah baris pada agenda.

- **Dokumen cetak:** Bukti Agenda.

- **Laporan:** Agenda per Bulan, Rekap Agenda per Kalender.

### F.42 Kasir Toko

**Folder:** kasir. Aplikasi kasir sederhana: produk, penjualan beralur status, struk, laporan, dan dashboard dari satu dataset.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| produk | kode, nama, kategori_id, stok, harga, status |
| penjualan | nomor, tgl, nama, metode, bayar, status |
| penjualan_item | penjualan_id, produk_id, jumlah, harga |

- **Alur status:** Penjualan: Draft → Dibayar → Selesai

- **Kolom hitung:** Nilai Stok = stok × harga; Subtotal = jumlah × harga; Total = jumlah #jml pada penjualan_item; Kembalian = bayar − #total.

- **Dokumen cetak:** Struk, Nota.

- **Laporan:** Rekap Produk, Penjualan per Bulan.

### F.43 Manajemen Kebencanaan

**Folder:** kebencanaan. Laporan kejadian bencana, prioritas, dan penanganan. Peta belum ada.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| kejadian | nomor, tgl, nama, pengaju, jenis_id, prioritas, status |
| tindak_kejadian | kejadian_id, tgl, nama, petugas |

- **Alur status:** Kejadian: Dilaporkan → Penanganan → Selesai

- **Kolom hitung:** Kejadian = jumlah baris pada kejadian.

- **Dokumen cetak:** Bukti Kejadian.

- **Laporan:** Kejadian per Bulan, Rekap Kejadian per Jenis.

### F.44 Kehutanan dan Lingkungan

**Folder:** kehutanan. Petak hutan, patroli, dan temuan lapangan. Peta/GIS belum ada; lokasi berupa teks.

| Tabel | Kolom |
| --- | --- |
| kawasan | kode, nama, status |
| petak | kode, nama, kawasan_id, lokasi, status |
| patroli | nomor, tgl, nama, petak_id, jenis, biaya, status |
| temuan | nomor, tgl, nama, petak_id, jenis, status |

- **Alur status:** Patroli: Direncanakan → Berjalan → Selesai; Temuan: Baru → Ditangani

- **Kolom hitung:** Patroli = jumlah baris pada patroli.

- **Dokumen cetak:** Bukti Patroli, Bukti Temuan.

- **Laporan:** Patroli per Bulan, Rekap Patroli per Petak, Temuan per Bulan, Rekap Temuan per Petak.

### F.45 Kepegawaian ASN dan e-Kinerja

**Folder:** kepegawaian-asn. Pegawai per unit dan penilaian kinerja bulanan atau tahunan.

| Tabel | Kolom |
| --- | --- |
| unit | kode, nama, status |
| pegawai | kode, nama, unit_id, telepon, alamat, status |
| kinerja | nomor, tgl, nama, pegawai_id, jenis, skor, status |

- **Alur status:** Kinerja: Diajukan → Dinilai

- **Kolom hitung:** Kinerja = jumlah baris pada kinerja.

- **Dokumen cetak:** Bukti Kinerja.

- **Laporan:** Kinerja per Bulan, Rekap Kinerja per Pegawai.

### F.46 Kependudukan

**Folder:** kependudukan. Penduduk per wilayah dan peristiwa kependudukan. Data pribadi sensitif: kebijakan enkripsi dan akses perlu diputuskan sebelum data nyata. Data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| wilayah | kode, nama, status |
| penduduk | kode, nama, wilayah_id, telepon, alamat, status |
| peristiwa | nomor, tgl, nama, penduduk_id, jenis, jumlah, status |

- **Alur status:** Peristiwa: Diajukan → Diverifikasi

- **Kolom hitung:** Peristiwa = jumlah baris pada peristiwa.

- **Dokumen cetak:** Bukti Peristiwa.

- **Laporan:** Peristiwa per Bulan, Rekap Peristiwa per Penduduk.

### F.47 Keuangan dan Akuntansi

**Folder:** keuangan-akuntansi. Bagan akun, jurnal berpasangan debit dan kredit, dan selisih per jurnal. Laporan keuangan formal belum ada.

| Tabel | Kolom |
| --- | --- |
| akun | kode, nama, jenis, status |
| jurnal | nomor, tgl, nama, status |
| jurnal_item | jurnal_id, akun_id, debit, kredit |

- **Alur status:** Jurnal: Draft → Posting

- **Kolom hitung:** Debit = jumlah debit pada jurnal_item; Kredit = jumlah kredit pada jurnal_item; Selisih = #debit − #kredit; Baris jurnal = jumlah baris pada jurnal_item.

- **Dokumen cetak:** Bukti Jurnal.

- **Laporan:** Jurnal per Bulan, Rekap Jurnal per Status.

### F.48 Klinik Hewan

**Folder:** klinik-hewan. Hewan per spesies, kunjungan periksa atau vaksin, dan biaya.

| Tabel | Kolom |
| --- | --- |
| spesies | kode, nama, status |
| hewan | kode, nama, spesies_id, telepon, alamat, status |
| kunjungan | nomor, tgl, nama, hewan_id, jenis, biaya, status |

- **Alur status:** Kunjungan: Dicatat → Dibayar

- **Kolom hitung:** Kunjungan = jumlah baris pada kunjungan.

- **Dokumen cetak:** Bukti Kunjungan.

- **Laporan:** Kunjungan per Bulan, Rekap Kunjungan per Hewan.

### F.49 Alat Kolaborasi Tim

**Folder:** kolaborasi-tim. Ruang tim, diskusi, dan pesan berurutan. Chat real-time belum ada; layar perlu dimuat ulang.

| Tabel | Kolom |
| --- | --- |
| ruang | kode, nama, status |
| diskusi | nomor, tgl, nama, penulis, ruang_id, status |
| pesan | diskusi_id, tgl, oleh, isi |

- **Alur status:** Diskusi: Terbuka → Ditutup

- **Kolom hitung:** Diskusi = jumlah baris pada diskusi.

- **Dokumen cetak:** Bukti Diskusi.

- **Laporan:** Diskusi per Bulan, Rekap Diskusi per Ruang.

### F.50 Manajemen Komunitas

**Folder:** komunitas. Anggota per kelompok, kegiatan komunitas, dan biaya kegiatan.

| Tabel | Kolom |
| --- | --- |
| kelompok | kode, nama, status |
| anggota | kode, nama, kelompok_id, telepon, alamat, status |
| kegiatan | nomor, tgl, nama, anggota_id, jenis, biaya, status |

- **Alur status:** Kegiatan: Dicatat → Diverifikasi

- **Kolom hitung:** Kegiatan = jumlah baris pada kegiatan.

- **Dokumen cetak:** Bukti Kegiatan.

- **Laporan:** Kegiatan per Bulan, Rekap Kegiatan per Anggota.

### F.51 Konseling Online

**Folder:** konseling-online. Jadwal sesi konselor dan klien. Data kesehatan jiwa sensitif: kebijakan privasi perlu diputuskan sebelum data nyata. Data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| konselor | kode, nama, kapasitas, tarif, status |
| klien | kode, nama, telepon, status |
| sesi | nomor, tgl, nama, klien_id, konselor_id, jam, tarif, status |

- **Alur status:** Sesi: Dijadwalkan → Berlangsung → Selesai → Batal

- **Kolom hitung:** Biaya = jam × tarif; Sesi = jumlah baris pada sesi; Sesi = jumlah baris pada sesi.

- **Dokumen cetak:** Bukti Sesi.

- **Laporan:** Sesi per Bulan, Rekap Sesi per Klien.

### F.52 Kontraktor dan Manajemen Konstruksi (RAB)

**Folder:** kontraktor-rab. Material, klien, dan rencana anggaran biaya per proyek dengan total otomatis.

| Tabel | Kolom |
| --- | --- |
| klien | kode, nama, telepon, status |
| material | kode, nama, satuan, harga, status |
| rab | nomor, tgl, nama, klien_id, status |
| rab_item | rab_id, material_id, jumlah, harga |

- **Alur status:** Rab: Draft → Disetujui → Berjalan → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_rab_item pada rab_item; Rab = jumlah baris pada rab; Rincian rab = jumlah baris pada rab_item.

- **Dokumen cetak:** Bukti Rab.

- **Laporan:** Rab per Bulan, Rekap Rab per Klien.

### F.53 Konverter File (Pencatat)

**Folder:** konverter-file. Versi sederhana: mencatat antrean dan riwayat konversi file per format. Konversi sungguhan butuh pustaka sisi klien di luar kit.

| Tabel | Kolom |
| --- | --- |
| format | kode, nama, ekstensi, status |
| konversi | nomor, tgl, nama, format_id, ukuran, status |

- **Alur status:** Konversi: Antre → Proses → Selesai

- **Kolom hitung:** Konversi = jumlah baris pada konversi.

- **Dokumen cetak:** Bukti Konversi.

- **Laporan:** Konversi per Bulan, Rekap Konversi per Format.

### F.54 Koperasi dan Simpan Pinjam

**Folder:** koperasi. Anggota, simpanan, pinjaman, dan angsuran. Bunga dan saldo otomatis belum dihitung.

| Tabel | Kolom |
| --- | --- |
| produk | kode, nama, status |
| anggota | kode, nama, produk_id, telepon, alamat, status |
| transaksi | nomor, tgl, nama, anggota_id, jenis, nominal, status |

- **Alur status:** Transaksi: Dicatat → Disetujui

- **Kolom hitung:** Transaksi = jumlah baris pada transaksi.

- **Dokumen cetak:** Bukti Transaksi.

- **Laporan:** Transaksi per Bulan, Rekap Transaksi per Anggota.

### F.55 Manajemen Kos dan Sewa Properti

**Folder:** kos-sewa. Kamar per blok, penyewa, dan tagihan sewa bulanan atau tahunan.

| Tabel | Kolom |
| --- | --- |
| blok | kode, nama, status |
| kamar | kode, nama, blok_id, lokasi, status |
| sewa | nomor, tgl, nama, kamar_id, jenis, biaya, status |

- **Alur status:** Sewa: Ditagih → Lunas

- **Kolom hitung:** Sewa = jumlah baris pada sewa.

- **Dokumen cetak:** Bukti Sewa.

- **Laporan:** Sewa per Bulan, Rekap Sewa per Kamar.

### F.56 Laboratorium dan Radiologi

**Folder:** laboratorium. Layanan pemeriksaan, pasien, dan order dari diterima sampai selesai. Citra DICOM tidak termasuk; data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| layanan | kode, nama, status |
| pasien | kode, nama, layanan_id, telepon, alamat, status |
| order | nomor, tgl, nama, pasien_id, jenis, biaya, status |

- **Alur status:** Order: Diterima → Dikerjakan → Selesai

- **Kolom hitung:** Order = jumlah baris pada order.

- **Dokumen cetak:** Bukti Order.

- **Laporan:** Order per Bulan, Rekap Order per Pasien.

### F.57 Langganan Digital

**Folder:** langganan-digital. Paket, pelanggan, dan tagihan berulang. Penagihan otomatis belum ada; tagihan dibuat manual.

| Tabel | Kolom |
| --- | --- |
| paket | kode, nama, status |
| pelanggan | kode, nama, paket_id, telepon, alamat, status |
| tagihan | nomor, tgl, nama, pelanggan_id, jenis, nominal, status |

- **Alur status:** Tagihan: Menunggu → Lunas

- **Kolom hitung:** Tagihan = jumlah baris pada tagihan.

- **Dokumen cetak:** Bukti Tagihan.

- **Laporan:** Tagihan per Bulan, Rekap Tagihan per Pelanggan.

### F.58 Laundry

**Folder:** laundry. Order cucian dengan status bertahap, rincian layanan, nota, dan rekap.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| layanan | kode, nama, satuan, harga, status |
| order | nomor, tgl, nama, pelanggan_id, status |
| order_item | order_id, layanan_id, jumlah, harga |

- **Alur status:** Order: Diterima → Dicuci → Selesai → Diambil

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_order_item pada order_item; Order = jumlah baris pada order; Rincian order = jumlah baris pada order_item.

- **Dokumen cetak:** Bukti Order.

- **Laporan:** Order per Bulan, Rekap Order per Pelanggan.

### F.59 Layanan Rumah Tangga On-Demand

**Folder:** layanan-rumah-tangga. Penyedia jasa, pelanggan, dan pesanan per jam. Pencocokan otomatis belum ada; penugasan manual.

| Tabel | Kolom |
| --- | --- |
| penyedia | kode, nama, kapasitas, tarif, status |
| pelanggan | kode, nama, telepon, status |
| pesanan | nomor, tgl, nama, pelanggan_id, penyedia_id, jam, tarif, status |

- **Alur status:** Pesanan: Dipesan → Berjalan → Selesai → Batal

- **Kolom hitung:** Biaya = jam × tarif; Pesanan = jumlah baris pada pesanan; Pesanan = jumlah baris pada pesanan.

- **Dokumen cetak:** Bukti Pesanan.

- **Laporan:** Pesanan per Bulan, Rekap Pesanan per Pelanggan.

### F.60 Lelang Online

**Folder:** lelang-online. Lot lelang, peserta, dan penawaran berurutan. Penawaran real-time belum ada; layar perlu dimuat ulang.

| Tabel | Kolom |
| --- | --- |
| lot | kode, nama, harga_awal, status |
| peserta | kode, nama, telepon, status |
| penawaran | nomor, tgl, nama, lot_id, peserta_id, nilai, status |

- **Alur status:** Penawaran: Masuk → Menang → Kalah

- **Kolom hitung:** Penawaran = jumlah baris pada penawaran; Penawaran = jumlah baris pada penawaran.

- **Dokumen cetak:** Bukti Penawaran.

- **Laporan:** Penawaran per Bulan, Rekap Penawaran per Lot.

### F.61 LIMS (Laboratorium Penelitian)

**Folder:** lims. Proyek, sampel, dan pengujian dari diterima sampai selesai.

| Tabel | Kolom |
| --- | --- |
| proyek | kode, nama, status |
| sampel | kode, nama, proyek_id, telepon, alamat, status |
| pengujian | nomor, tgl, nama, sampel_id, jenis, hasil, status |

- **Alur status:** Pengujian: Diterima → Diuji → Selesai

- **Kolom hitung:** Pengujian = jumlah baris pada pengujian.

- **Dokumen cetak:** Bukti Pengujian.

- **Laporan:** Pengujian per Bulan, Rekap Pengujian per Sampel.

### F.62 Logistik dan Pengiriman

**Folder:** logistik-pengiriman. Pengiriman paket dengan status manual, rincian barang, dan biaya. Pelacakan GPS tidak termasuk.

| Tabel | Kolom |
| --- | --- |
| pengirim | kode, nama, telepon, status |
| layanan | kode, nama, satuan, harga, status |
| pengiriman | nomor, tgl, nama, pengirim_id, status |
| pengiriman_item | pengiriman_id, layanan_id, jumlah, harga |

- **Alur status:** Pengiriman: Diterima → Dikirim → Tiba

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pengiriman_item pada pengiriman_item; Pengiriman = jumlah baris pada pengiriman; Rincian pengiriman = jumlah baris pada pengiriman_item.

- **Dokumen cetak:** Bukti Pengiriman.

- **Laporan:** Pengiriman per Bulan, Rekap Pengiriman per Pengirim.

### F.63 Loyalty, Poin dan Kupon

**Folder:** loyalty-poin. Member per level, transaksi poin tambah dan tukar, serta rekap per bulan.

| Tabel | Kolom |
| --- | --- |
| level | kode, nama, status |
| member | kode, nama, level_id, telepon, alamat, status |
| transaksi | nomor, tgl, nama, member_id, jenis, poin, status |

- **Alur status:** Transaksi: Dicatat → Valid

- **Kolom hitung:** Transaksi = jumlah baris pada transaksi.

- **Dokumen cetak:** Bukti Transaksi.

- **Laporan:** Transaksi per Bulan, Rekap Transaksi per Member.

### F.64 Manajemen Aset

**Folder:** manajemen-aset. Daftar aset per kategori dan lokasi, kondisi, serta jadwal dan biaya pemeliharaan.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| aset | kode, nama, kategori_id, lokasi, status |
| pemeliharaan | nomor, tgl, nama, aset_id, jenis, biaya, status |

- **Alur status:** Pemeliharaan: Direncanakan → Berjalan → Selesai

- **Kolom hitung:** Pemeliharaan = jumlah baris pada pemeliharaan.

- **Dokumen cetak:** Bukti Pemeliharaan.

- **Laporan:** Pemeliharaan per Bulan, Rekap Pemeliharaan per Aset.

### F.65 Manajemen Dokumen dan Arsip

**Folder:** manajemen-dokumen. Dokumen per kategori, riwayat versi, pengesahan, dan arsip. Tanda tangan tersertifikasi butuh penyelenggara eksternal.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| dokumen | nomor, tgl, nama, penulis, kategori_id, status |
| versi | dokumen_id, tgl, oleh, isi |

- **Alur status:** Dokumen: Draf → Disahkan → Arsip

- **Kolom hitung:** Dokumen = jumlah baris pada dokumen.

- **Dokumen cetak:** Bukti Dokumen.

- **Laporan:** Dokumen per Bulan, Rekap Dokumen per Kategori.

### F.66 Manajemen Energi

**Folder:** manajemen-energi. Meter listrik, air, dan gas dengan pembacaan manual serta biaya. Sensor otomatis tidak termasuk.

| Tabel | Kolom |
| --- | --- |
| sumber | kode, nama, status |
| meter | kode, nama, sumber_id, lokasi, status |
| pembacaan | nomor, tgl, nama, meter_id, jenis, biaya, status |

- **Alur status:** Pembacaan: Dicatat → Diverifikasi

- **Kolom hitung:** Pembacaan = jumlah baris pada pembacaan.

- **Dokumen cetak:** Bukti Pembacaan.

- **Laporan:** Pembacaan per Bulan, Rekap Pembacaan per Meter.

### F.67 Manajemen Event

**Folder:** manajemen-event. Acara, peserta, registrasi tiket, dan check-in kehadiran.

| Tabel | Kolom |
| --- | --- |
| acara | kode, nama, status |
| peserta | kode, nama, acara_id, telepon, alamat, status |
| registrasi | nomor, tgl, nama, peserta_id, jenis, tiket, status |

- **Alur status:** Registrasi: Terdaftar → Hadir

- **Kolom hitung:** Registrasi = jumlah baris pada registrasi.

- **Dokumen cetak:** Bukti Registrasi.

- **Laporan:** Registrasi per Bulan, Rekap Registrasi per Peserta.

### F.68 Manajemen Franchise

**Folder:** manajemen-franchise. Gerai per wilayah, royalti, dan penagihan biaya waralaba.

| Tabel | Kolom |
| --- | --- |
| wilayah | kode, nama, status |
| gerai | kode, nama, wilayah_id, telepon, alamat, status |
| royalti | nomor, tgl, nama, gerai_id, jenis, nominal, status |

- **Alur status:** Royalti: Ditagih → Lunas

- **Kolom hitung:** Royalti = jumlah baris pada royalti.

- **Dokumen cetak:** Bukti Royalti.

- **Laporan:** Royalti per Bulan, Rekap Royalti per Gerai.

### F.69 Manajemen Gedung dan Fasilitas

**Folder:** manajemen-gedung. Ruangan, penyewa, dan jadwal pemakaian fasilitas beserta biayanya.

| Tabel | Kolom |
| --- | --- |
| ruangan | kode, nama, kapasitas, tarif, status |
| penyewa | kode, nama, telepon, status |
| pemakaian | nomor, tgl, nama, penyewa_id, ruangan_id, jam, tarif, status |

- **Alur status:** Pemakaian: Dipesan → Checkin → Selesai → Batal

- **Kolom hitung:** Biaya = jam × tarif; Pemakaian = jumlah baris pada pemakaian; Pemakaian = jumlah baris pada pemakaian.

- **Dokumen cetak:** Bukti Pemakaian.

- **Laporan:** Pemakaian per Bulan, Rekap Pemakaian per Penyewa.

### F.70 Manajemen Legal dan Kasus

**Folder:** manajemen-legal. Perkara per jenis, prioritas, tahap penanganan, dan catatan tindakan.

| Tabel | Kolom |
| --- | --- |
| perkara | kode, nama, status |
| kasus | nomor, tgl, nama, pengaju, perkara_id, prioritas, status |
| tindak_kasus | kasus_id, tgl, nama, petugas |

- **Alur status:** Kasus: Dibuka → Proses → Ditutup

- **Kolom hitung:** Kasus = jumlah baris pada kasus.

- **Dokumen cetak:** Bukti Kasus.

- **Laporan:** Kasus per Bulan, Rekap Kasus per Perkara.

### F.71 Manajemen Proyek

**Folder:** manajemen-proyek. Proyek, tugas berprioritas, status pengerjaan, dan catatan tindak lanjut.

| Tabel | Kolom |
| --- | --- |
| proyek | kode, nama, status |
| tugas | nomor, tgl, nama, pengaju, proyek_id, prioritas, status |
| tindak_tugas | tugas_id, tgl, nama, petugas |

- **Alur status:** Tugas: Todo → Dikerjakan → Selesai

- **Kolom hitung:** Tugas = jumlah baris pada tugas.

- **Dokumen cetak:** Bukti Tugas.

- **Laporan:** Tugas per Bulan, Rekap Tugas per Proyek.

### F.72 Manajemen Sekolah

**Folder:** manajemen-sekolah. Kelas, siswa, nilai, dan absensi harian.

| Tabel | Kolom |
| --- | --- |
| kelas | kode, nama, status |
| siswa | kode, nama, kelas_id, telepon, alamat, status |
| nilai | nomor, tgl, nama, siswa_id, jenis, skor, status |
| absensi | nomor, tgl, nama, siswa_id, jenis, status |

- **Alur status:** Nilai: Dicatat → Final; Absensi: Dicatat → Valid

- **Kolom hitung:** Nilai = jumlah baris pada nilai.

- **Dokumen cetak:** Bukti Nilai, Bukti Absensi.

- **Laporan:** Nilai per Bulan, Rekap Nilai per Siswa, Absensi per Bulan, Rekap Absensi per Siswa.

### F.73 Marketplace

**Folder:** marketplace. Penjual, produk, dan pesanan. Pemisahan multi-vendor, komisi, dan pembayaran belum otomatis.

| Tabel | Kolom |
| --- | --- |
| pembeli | kode, nama, telepon, status |
| produk | kode, nama, satuan, stok, harga, status |
| penjual | kode, nama, telepon, status |
| pesanan | nomor, tgl, nama, pembeli_id, status |
| pesanan_item | pesanan_id, produk_id, jumlah, harga |

- **Alur status:** Pesanan: Baru → Dibayar → Dikirim → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pesanan_item pada pesanan_item; Pesanan = jumlah baris pada pesanan; Rincian pesanan = jumlah baris pada pesanan_item.

- **Dokumen cetak:** Bukti Pesanan.

- **Laporan:** Pesanan per Bulan, Rekap Pesanan per Pembeli.

### F.74 Marketplace Tutor dan Les Privat

**Folder:** marketplace-tutor. Tutor, murid, sesi les berbiaya, dan pembayaran. Pencocokan otomatis belum ada.

| Tabel | Kolom |
| --- | --- |
| tutor | kode, nama, kapasitas, tarif, status |
| murid | kode, nama, telepon, status |
| sesi | nomor, tgl, nama, murid_id, tutor_id, jam, tarif, status |
| pembayaran | nomor, tgl, nama, sesi_id, nominal, status |

- **Alur status:** Sesi: Dipesan → Checkin → Selesai → Batal; Pembayaran: Menunggu → Lunas

- **Kolom hitung:** Biaya = jam × tarif; Sesi = jumlah baris pada sesi; Sesi = jumlah baris pada sesi.

- **Dokumen cetak:** Bukti Sesi, Bukti Pembayaran.

- **Laporan:** Sesi per Bulan, Rekap Sesi per Murid, Pembayaran per Bulan, Rekap Pembayaran per Sesi.

### F.75 Manajemen Masjid dan Rumah Ibadah

**Folder:** masjid. Jamaah per bidang, penerimaan infaq, zakat, wakaf, dan penyalurannya.

| Tabel | Kolom |
| --- | --- |
| bidang | kode, nama, status |
| jamaah | kode, nama, bidang_id, telepon, alamat, status |
| infaq | nomor, tgl, nama, jamaah_id, jenis, nominal, status |

- **Alur status:** Infaq: Dicatat → Disalurkan

- **Kolom hitung:** Infaq = jumlah baris pada infaq.

- **Dokumen cetak:** Bukti Infaq.

- **Laporan:** Infaq per Bulan, Rekap Infaq per Jamaah.

### F.76 Manajemen Industri (MES)

**Folder:** mes-industri. Lini dan mesin, catatan produksi dan perawatan, serta biaya. Integrasi mesin tidak termasuk.

| Tabel | Kolom |
| --- | --- |
| lini | kode, nama, status |
| mesin | kode, nama, lini_id, lokasi, status |
| produksi | nomor, tgl, nama, mesin_id, jenis, biaya, status |

- **Alur status:** Produksi: Direncanakan → Berjalan → Selesai

- **Kolom hitung:** Produksi = jumlah baris pada produksi.

- **Dokumen cetak:** Bukti Produksi.

- **Laporan:** Produksi per Bulan, Rekap Produksi per Mesin.

### F.77 Monitoring dan Analytics (Pencatat)

**Folder:** monitoring-analytics. Sumber pantau dan peringatan yang dicatat manual. Penampungan log dan metrik otomatis belum ada.

| Tabel | Kolom |
| --- | --- |
| sumber | kode, nama, jenis, status |
| peringatan | nomor, tgl, nama, sumber_id, tingkat, status |

- **Alur status:** Peringatan: Baru → Ditangani → Selesai

- **Kolom hitung:** Peringatan = jumlah baris pada peringatan.

- **Dokumen cetak:** Bukti Peringatan.

- **Laporan:** Peringatan per Bulan, Rekap Peringatan per Sumber.

### F.78 Note-taking dan Mind Map (Catatan)

**Folder:** note-taking. Versi catatan: buku catatan, isi, dan status draf atau final. Kanvas whiteboard dan mind map belum ada.

| Tabel | Kolom |
| --- | --- |
| buku | kode, nama, status |
| catatan | nomor, tgl, nama, buku_id, isi, status |

- **Alur status:** Catatan: Draf → Final

- **Kolom hitung:** Catatan = jumlah baris pada catatan.

- **Laporan:** Catatan per Bulan, Rekap Catatan per Buku.

### F.79 Manajemen Organisasi dan Keanggotaan

**Folder:** organisasi-keanggotaan. Anggota per bidang, iuran, dan rekap keanggotaan.

| Tabel | Kolom |
| --- | --- |
| bidang | kode, nama, status |
| anggota | kode, nama, bidang_id, telepon, alamat, status |
| iuran | nomor, tgl, nama, anggota_id, jenis, nominal, status |

- **Alur status:** Iuran: Dicatat → Lunas

- **Kolom hitung:** Iuran = jumlah baris pada iuran.

- **Dokumen cetak:** Bukti Iuran.

- **Laporan:** Iuran per Bulan, Rekap Iuran per Anggota.

### F.80 Pajak Online (Pencatat)

**Folder:** pajak-online. Jenis pajak, wajib pajak, dan setoran tercatat. Perhitungan, e-filing, dan regulasi pajak tidak dimodelkan.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| wajib | kode, nama, jenis_id, telepon, alamat, status |
| setoran | nomor, tgl, nama, wajib_id, jenis, nominal, status |

- **Alur status:** Setoran: Dicatat → Disetor

- **Kolom hitung:** Setoran = jumlah baris pada setoran.

- **Dokumen cetak:** Bukti Setoran.

- **Laporan:** Setoran per Bulan, Rekap Setoran per Wajib.

### F.81 Manajemen Panti dan Yayasan

**Folder:** panti-yayasan. Penghuni per program, bantuan dan donasi masuk, serta rekap per bulan.

| Tabel | Kolom |
| --- | --- |
| program | kode, nama, status |
| penghuni | kode, nama, program_id, telepon, alamat, status |
| bantuan | nomor, tgl, nama, penghuni_id, jenis, nominal, status |

- **Alur status:** Bantuan: Dicatat → Diverifikasi

- **Kolom hitung:** Bantuan = jumlah baris pada bantuan.

- **Dokumen cetak:** Bukti Bantuan.

- **Laporan:** Bantuan per Bulan, Rekap Bantuan per Penghuni.

### F.82 Parkir

**Folder:** parkir. Aplikasi parkir sederhana: area, kendaraan langganan, karcis beralur status, biaya, laporan, dan dashboard dari satu dataset.

| Tabel | Kolom |
| --- | --- |
| area | kode, nama, kapasitas, status |
| kendaraan | kode, nama, jenis, pemilik, status |
| karcis | nomor, tgl, plat, jenis, area_id, kendaraan_id, jam, tarif, status |

- **Alur status:** Karcis Parkir: Masuk → Keluar

- **Kolom hitung:** Biaya = jam × tarif; Karcis = jumlah baris pada karcis.

- **Dokumen cetak:** Karcis Parkir.

- **Laporan:** Rekap Parkir per Area, Parkir per Bulan.

### F.83 Peer Review dan Manajemen Konferensi

**Folder:** peer-review. Konferensi, penulis, naskah, dan skor review sampai keputusan.

| Tabel | Kolom |
| --- | --- |
| konferensi | kode, nama, status |
| penulis | kode, nama, konferensi_id, telepon, alamat, status |
| naskah | nomor, tgl, nama, penulis_id, jenis, skor, status |

- **Alur status:** Naskah: Diajukan → Direview → Diterima

- **Kolom hitung:** Naskah = jumlah baris pada naskah.

- **Dokumen cetak:** Bukti Naskah.

- **Laporan:** Naskah per Bulan, Rekap Naskah per Penulis.

### F.84 Manajemen Pemilu

**Folder:** pemilu. Daerah pemilihan, calon, dan rekap suara per tingkat. Aturan regulasi pemilu belum dimodelkan.

| Tabel | Kolom |
| --- | --- |
| dapil | kode, nama, status |
| calon | kode, nama, dapil_id, telepon, alamat, status |
| rekap | nomor, tgl, nama, calon_id, jenis, suara, status |

- **Alur status:** Rekap: Dicatat → Disahkan

- **Kolom hitung:** Rekap = jumlah baris pada rekap.

- **Dokumen cetak:** Bukti Rekap.

- **Laporan:** Rekap per Bulan, Rekap Rekap per Calon.

### F.85 Penelitian dan PkM

**Folder:** penelitian-pkm. Skema hibah, peneliti, proposal, dan dana yang diajukan.

| Tabel | Kolom |
| --- | --- |
| skema | kode, nama, status |
| peneliti | kode, nama, skema_id, telepon, alamat, status |
| proposal | nomor, tgl, nama, peneliti_id, jenis, dana, status |

- **Alur status:** Proposal: Diajukan → Direview → Disetujui

- **Kolom hitung:** Proposal = jumlah baris pada proposal.

- **Dokumen cetak:** Bukti Proposal.

- **Laporan:** Proposal per Bulan, Rekap Proposal per Peneliti.

### F.86 Pengaduan Masyarakat

**Folder:** pengaduan. Terima pengaduan warga, tindak lanjut petugas, dan rekap per kategori.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| pengaduan | nomor, tgl, nama, pengaju, kategori_id, prioritas, status |
| tindak_pengaduan | pengaduan_id, tgl, nama, petugas |

- **Alur status:** Pengaduan: Masuk → Diproses → Selesai

- **Kolom hitung:** Pengaduan = jumlah baris pada pengaduan.

- **Dokumen cetak:** Bukti Pengaduan.

- **Laporan:** Pengaduan per Bulan, Rekap Pengaduan per Kategori.

### F.87 Manajemen Perikanan

**Folder:** perikanan. Kolam per komoditas, pakan, perawatan, dan panen beserta biayanya.

| Tabel | Kolom |
| --- | --- |
| komoditas | kode, nama, status |
| kolam | kode, nama, komoditas_id, lokasi, status |
| kegiatan | nomor, tgl, nama, kolam_id, jenis, biaya, status |

- **Alur status:** Kegiatan: Direncanakan → Berjalan → Selesai

- **Kolom hitung:** Kegiatan = jumlah baris pada kegiatan.

- **Dokumen cetak:** Bukti Kegiatan.

- **Laporan:** Kegiatan per Bulan, Rekap Kegiatan per Kolam.

### F.88 Perizinan Online

**Folder:** perizinan-online. Jenis izin, permohonan, verifikasi berjenjang, dan penerbitan.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| permohonan | nomor, tgl, nama, pengaju, jenis_id, prioritas, status |
| tindak_permohonan | permohonan_id, tgl, nama, petugas |

- **Alur status:** Permohonan: Diajukan → Verifikasi → Terbit

- **Kolom hitung:** Permohonan = jumlah baris pada permohonan.

- **Dokumen cetak:** Bukti Permohonan.

- **Laporan:** Permohonan per Bulan, Rekap Permohonan per Jenis.

### F.89 Perpustakaan

**Folder:** perpustakaan. Aplikasi perpustakaan sederhana: koleksi buku, anggota, peminjaman beralur status, laporan, dan dashboard dari satu dataset.

| Tabel | Kolom |
| --- | --- |
| kategori | kode, nama, status |
| buku | kode, nama, pengarang, kategori_id, tahun, stok, status |
| anggota | kode, nama, telepon, tgl, status |
| peminjaman | nomor, tgl, anggota_id, jatuh_tempo, denda, status |
| peminjaman_item | peminjaman_id, buku_id, jumlah |

- **Alur status:** Peminjaman: Dipinjam → Dikembalikan

- **Kolom hitung:** Buku = jumlah jumlah pada peminjaman_item.

- **Dokumen cetak:** Bukti Peminjaman.

- **Laporan:** Rekap Buku, Peminjaman per Bulan.

### F.90 Persuratan dan Naskah Dinas

**Folder:** persuratan. Surat per jenis, disposisi, dan pengarsipan naskah dinas.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| surat | nomor, tgl, nama, penulis, jenis_id, status |
| disposisi | surat_id, tgl, oleh, isi |

- **Alur status:** Surat: Draf → Dikirim → Diarsipkan

- **Kolom hitung:** Surat = jumlah baris pada surat.

- **Dokumen cetak:** Bukti Surat.

- **Laporan:** Surat per Bulan, Rekap Surat per Jenis.

### F.91 Pesantren dan Manajemen TPQ

**Folder:** pesantren-tpq. Santri per kelas, penilaian hafalan atau akademik, dan rekap nilai.

| Tabel | Kolom |
| --- | --- |
| kelas | kode, nama, status |
| santri | kode, nama, kelas_id, telepon, alamat, status |
| penilaian | nomor, tgl, nama, santri_id, jenis, nilai, status |

- **Alur status:** Penilaian: Dicatat → Dinilai

- **Kolom hitung:** Penilaian = jumlah baris pada penilaian.

- **Dokumen cetak:** Bukti Penilaian.

- **Laporan:** Penilaian per Bulan, Rekap Penilaian per Santri.

### F.92 Peternakan dan Pertanian

**Folder:** peternakan-pertanian. Kandang atau lahan per komoditas, kegiatan harian, dan biaya produksi.

| Tabel | Kolom |
| --- | --- |
| komoditas | kode, nama, status |
| lahan | kode, nama, komoditas_id, lokasi, status |
| kegiatan | nomor, tgl, nama, lahan_id, jenis, biaya, status |

- **Alur status:** Kegiatan: Direncanakan → Berjalan → Selesai

- **Kolom hitung:** Kegiatan = jumlah baris pada kegiatan.

- **Dokumen cetak:** Bukti Kegiatan.

- **Laporan:** Kegiatan per Bulan, Rekap Kegiatan per Lahan.

### F.93 Pengecekan Plagiarisme

**Folder:** plagiarisme. Koleksi sendiri, penulis, dan hasil pengecekan kemiripan yang diinput manual. Pembanding web dan mesin pembanding tidak termasuk.

| Tabel | Kolom |
| --- | --- |
| koleksi | kode, nama, status |
| penulis | kode, nama, koleksi_id, telepon, alamat, status |
| pengecekan | nomor, tgl, nama, penulis_id, jenis, kemiripan, status |

- **Alur status:** Pengecekan: Antre → Selesai

- **Kolom hitung:** Pengecekan = jumlah baris pada pengecekan.

- **Dokumen cetak:** Bukti Pengecekan.

- **Laporan:** Pengecekan per Bulan, Rekap Pengecekan per Penulis.

### F.94 Penerimaan Mahasiswa Baru (PMB)

**Folder:** pmb. Program studi, pendaftar, verifikasi berkas, dan jadwal tes seleksi.

| Tabel | Kolom |
| --- | --- |
| prodi | kode, nama, status |
| pendaftar | kode, nama, prodi_id, telepon, alamat, status |
| pendaftaran | nomor, tgl, nama, pendaftar_id, jenis, biaya, status |
| tes | nomor, tgl, nama, pendaftar_id, skor, status |

- **Alur status:** Pendaftaran: Diajukan → Verifikasi → Diterima; Tes seleksi: Terjadwal → Selesai

- **Kolom hitung:** Pendaftaran = jumlah baris pada pendaftaran.

- **Dokumen cetak:** Bukti Pendaftaran, Bukti Tes seleksi.

- **Laporan:** Pendaftaran per Bulan, Rekap Pendaftaran per Pendaftar, Tes seleksi per Bulan, Rekap Tes seleksi per Pendaftar.

### F.95 Polling dan E-Voting Organisasi

**Folder:** polling-evoting. Polling, pilihan, dan suara tercatat per kode anonim. Anonimitas dan integritas kriptografis belum ada; hanya untuk pemungutan suara tidak kritis.

| Tabel | Kolom |
| --- | --- |
| polling | kode, nama, status |
| pilihan | kode, nama, polling_id, status |
| suara | nomor, tgl, nama, pilihan_id, status |

- **Alur status:** Suara: Sah → Batal

- **Kolom hitung:** Suara = jumlah baris pada suara.

- **Laporan:** Suara per Bulan, Rekap Suara per Pilihan.

### F.96 Portal Alumni

**Folder:** portal-alumni. Data alumni per angkatan, kegiatan, donasi, dan mentoring.

| Tabel | Kolom |
| --- | --- |
| angkatan | kode, nama, status |
| alumni | kode, nama, angkatan_id, telepon, alamat, status |
| kontribusi | nomor, tgl, nama, alumni_id, jenis, nominal, status |

- **Alur status:** Kontribusi: Dicatat → Diverifikasi

- **Kolom hitung:** Kontribusi = jumlah baris pada kontribusi.

- **Dokumen cetak:** Bukti Kontribusi.

- **Laporan:** Kontribusi per Bulan, Rekap Kontribusi per Alumni.

### F.97 Portal Desa dan Smart Village

**Folder:** portal-desa. Layanan administrasi desa: permohonan warga, prioritas, dan tindak lanjut.

| Tabel | Kolom |
| --- | --- |
| layanan | kode, nama, status |
| permohonan | nomor, tgl, nama, pengaju, layanan_id, prioritas, status |
| tindak_permohonan | permohonan_id, tgl, nama, petugas |

- **Alur status:** Permohonan: Diajukan → Diproses → Selesai

- **Kolom hitung:** Permohonan = jumlah baris pada permohonan.

- **Dokumen cetak:** Bukti Permohonan.

- **Laporan:** Permohonan per Bulan, Rekap Permohonan per Layanan.

### F.98 Print on Demand

**Folder:** print-on-demand. Produk cetak, pesanan, dan produksi. Editor desain belum ada; berkas desain dirujuk lewat keterangan.

| Tabel | Kolom |
| --- | --- |
| pelanggan | kode, nama, telepon, status |
| produk | kode, nama, satuan, harga, status |
| pesanan | nomor, tgl, nama, pelanggan_id, status |
| pesanan_item | pesanan_id, produk_id, jumlah, harga |

- **Alur status:** Pesanan: Baru → Produksi → Dikirim

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pesanan_item pada pesanan_item; Pesanan = jumlah baris pada pesanan; Rincian pesanan = jumlah baris pada pesanan_item.

- **Dokumen cetak:** Bukti Pesanan.

- **Laporan:** Pesanan per Bulan, Rekap Pesanan per Pelanggan.

### F.99 Real Estate dan Listing Properti

**Folder:** real-estate. Listing properti, agen, dan inkuiri calon pembeli sampai deal. SEO/SSR belum ada.

| Tabel | Kolom |
| --- | --- |
| agen | kode, nama, telepon, status |
| properti | kode, nama, tipe, harga, status |
| inkuiri | nomor, tgl, nama, properti_id, agen_id, status |

- **Alur status:** Inkuiri: Baru → Survei → Deal

- **Kolom hitung:** Inkuiri = jumlah baris pada inkuiri; Inkuiri = jumlah baris pada inkuiri.

- **Dokumen cetak:** Bukti Inkuiri.

- **Laporan:** Inkuiri per Bulan, Rekap Inkuiri per Properti.

### F.100 Rekam Medis Elektronik (Pencatat)

**Folder:** rekam-medis. Pasien per poli, kunjungan, dan tindakan berbiaya. Privasi dan regulasi data kesehatan belum diterapkan: tanpa login atau enkripsi, jangan isi data nyata. Data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| poli | kode, nama, status |
| pasien | kode, nama, poli_id, telepon, alamat, status |
| kunjungan | nomor, tgl, nama, pasien_id, jenis, biaya, status |
| tindakan | kunjungan_id, nama, jumlah, harga |

- **Alur status:** Kunjungan: Dicatat → Dibayar

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_tindakan pada tindakan; Kunjungan = jumlah baris pada kunjungan.

- **Dokumen cetak:** Bukti Kunjungan.

- **Laporan:** Kunjungan per Bulan, Rekap Kunjungan per Pasien.

### F.101 Manajemen Relawan

**Folder:** relawan. Data relawan per divisi, penugasan kegiatan, dan jam kontribusi.

| Tabel | Kolom |
| --- | --- |
| divisi | kode, nama, status |
| relawan | kode, nama, divisi_id, telepon, alamat, status |
| penugasan | nomor, tgl, nama, relawan_id, jenis, jam, status |

- **Alur status:** Penugasan: Ditugaskan → Selesai

- **Kolom hitung:** Penugasan = jumlah baris pada penugasan.

- **Dokumen cetak:** Bukti Penugasan.

- **Laporan:** Penugasan per Bulan, Rekap Penugasan per Relawan.

### F.102 Rental Kendaraan

**Folder:** rental-kendaraan. Armada, penyewa, sewa per hari, dan biaya total.

| Tabel | Kolom |
| --- | --- |
| kendaraan | kode, nama, kapasitas, tarif, status |
| penyewa | kode, nama, telepon, status |
| sewa | nomor, tgl, nama, penyewa_id, kendaraan_id, hari, tarif, status |

- **Alur status:** Sewa: Dipesan → Berjalan → Kembali → Batal

- **Kolom hitung:** Biaya = hari × tarif; Sewa = jumlah baris pada sewa; Sewa = jumlah baris pada sewa.

- **Dokumen cetak:** Bukti Sewa.

- **Laporan:** Sewa per Bulan, Rekap Sewa per Penyewa.

### F.103 Repository Institusi dan Jurnal (OJS)

**Folder:** repository-ojs. Jurnal, naskah, ulasan reviewer, dan penerbitan.

| Tabel | Kolom |
| --- | --- |
| jurnal | kode, nama, status |
| naskah | nomor, tgl, nama, penulis, jurnal_id, status |
| ulasan | naskah_id, tgl, oleh, isi |

- **Alur status:** Naskah: Diajukan → Review → Terbit

- **Kolom hitung:** Naskah = jumlah baris pada naskah.

- **Dokumen cetak:** Bukti Naskah.

- **Laporan:** Naskah per Bulan, Rekap Naskah per Jurnal.

### F.104 Research Data Management

**Folder:** research-data. Proyek riset, peneliti, dan dataset beralur draf, review, terbit.

| Tabel | Kolom |
| --- | --- |
| proyek | kode, nama, status |
| peneliti | kode, nama, proyek_id, telepon, alamat, status |
| dataset | nomor, tgl, nama, peneliti_id, jenis, ukuran, status |

- **Alur status:** Dataset: Draf → Review → Terbit

- **Kolom hitung:** Dataset = jumlah baris pada dataset.

- **Dokumen cetak:** Bukti Dataset.

- **Laporan:** Dataset per Bulan, Rekap Dataset per Peneliti.

### F.105 Resep dan Meal Planner

**Folder:** resep-meal-planner. Simpan resep, hitung biaya bahan, dan jadwalkan menu masak.

| Tabel | Kolom |
| --- | --- |
| bahan | kode, nama, satuan, status |
| resep | nomor, tgl, nama, kategori, porsi, status |
| komposisi | resep_id, bahan_id, jumlah, harga |

- **Alur status:** Resep: Rencana → Dimasak → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_komposisi pada komposisi; Komposisi bahan = jumlah baris pada komposisi.

- **Dokumen cetak:** Bukti Resep.

- **Laporan:** Resep per Bulan, Rekap Resep per Status.

### F.106 Reservasi Hotel

**Folder:** reservasi-hotel. Kamar, tamu, reservasi per malam, check-in dan check-out.

| Tabel | Kolom |
| --- | --- |
| kamar | kode, nama, kapasitas, tarif, status |
| tamu | kode, nama, telepon, status |
| reservasi | nomor, tgl, nama, tamu_id, kamar_id, malam, tarif, status |

- **Alur status:** Reservasi: Dipesan → Checkin → Checkout → Batal

- **Kolom hitung:** Biaya = malam × tarif; Reservasi = jumlah baris pada reservasi; Reservasi = jumlah baris pada reservasi.

- **Dokumen cetak:** Bukti Reservasi.

- **Laporan:** Reservasi per Bulan, Rekap Reservasi per Tamu.

### F.107 Reservasi Restoran

**Folder:** reservasi-restoran. Meja, tamu, reservasi per orang dengan deposit, dan kehadiran.

| Tabel | Kolom |
| --- | --- |
| meja | kode, nama, kapasitas, tarif, status |
| tamu | kode, nama, telepon, status |
| reservasi | nomor, tgl, nama, tamu_id, meja_id, orang, tarif, status |

- **Alur status:** Reservasi: Dipesan → Checkin → Selesai → Batal

- **Kolom hitung:** Biaya = orang × tarif; Reservasi = jumlah baris pada reservasi; Reservasi = jumlah baris pada reservasi.

- **Dokumen cetak:** Bukti Reservasi.

- **Laporan:** Reservasi per Bulan, Rekap Reservasi per Tamu.

### F.108 Review dan Rating

**Folder:** review-rating. Kumpulkan ulasan dan rating produk, moderasi sebelum ditampilkan, dan rekap per produk.

| Tabel | Kolom |
| --- | --- |
| produk | kode, nama, kategori, status |
| ulasan | nomor, tgl, nama, produk_id, reviewer, rating, status |

- **Alur status:** Ulasan: Menunggu → Disetujui → Ditolak

- **Kolom hitung:** Ulasan = jumlah baris pada ulasan.

- **Dokumen cetak:** Bukti Ulasan.

- **Laporan:** Ulasan per Bulan, Rekap Ulasan per Produk.

### F.109 Salon dan Spa Booking

**Folder:** salon-spa. Reservasi perawatan dengan terapis, durasi, dan biaya, lengkap dengan rekap.

| Tabel | Kolom |
| --- | --- |
| terapis | kode, nama, kapasitas, tarif, status |
| pelanggan | kode, nama, telepon, status |
| reservasi | nomor, tgl, nama, pelanggan_id, terapis_id, jam, tarif, status |

- **Alur status:** Reservasi: Dipesan → Checkin → Selesai → Batal

- **Kolom hitung:** Biaya = jam × tarif; Reservasi = jumlah baris pada reservasi; Reservasi = jumlah baris pada reservasi.

- **Dokumen cetak:** Bukti Reservasi.

- **Laporan:** Reservasi per Bulan, Rekap Reservasi per Pelanggan.

### F.110 Manajemen Sampah dan Lingkungan

**Folder:** sampah-lingkungan. Titik pengumpulan sampah per jenis, jadwal pengangkutan, dan biaya operasional.

| Tabel | Kolom |
| --- | --- |
| jenis | kode, nama, status |
| titik | kode, nama, jenis_id, lokasi, status |
| pengangkutan | nomor, tgl, nama, titik_id, jenis, biaya, status |

- **Alur status:** Pengangkutan: Dijadwalkan → Diangkut → Selesai

- **Kolom hitung:** Pengangkutan = jumlah baris pada pengangkutan.

- **Dokumen cetak:** Bukti Pengangkutan.

- **Laporan:** Pengangkutan per Bulan, Rekap Pengangkutan per Titik.

### F.111 Smart City Dashboard

**Folder:** smart-city. Titik pantau per sektor dan laporan kondisi. Prototipe dashboard; integrasi sensor tidak termasuk.

| Tabel | Kolom |
| --- | --- |
| sektor | kode, nama, status |
| titik | kode, nama, sektor_id, lokasi, status |
| laporan | nomor, tgl, nama, titik_id, jenis, biaya, status |

- **Alur status:** Laporan: Baru → Ditangani → Selesai

- **Kolom hitung:** Laporan = jumlah baris pada laporan.

- **Dokumen cetak:** Bukti Laporan.

- **Laporan:** Laporan per Bulan, Rekap Laporan per Titik.

### F.112 Social Media Scheduler (Perencana)

**Folder:** social-scheduler. Akun media sosial dan jadwal posting. Penayangan otomatis lewat API platform belum ada; hanya perencanaan.

| Tabel | Kolom |
| --- | --- |
| akun | kode, nama, platform, status |
| jadwal | nomor, tgl, nama, akun_id, isi, status |

- **Alur status:** Jadwal: Draf → Terjadwal → Terbit

- **Kolom hitung:** Jadwal = jumlah baris pada jadwal.

- **Laporan:** Jadwal per Bulan, Rekap Jadwal per Akun.

### F.113 Status Page dan Incident Management

**Folder:** status-page. Status layanan dan insiden berdampak. Pemantauan dan pembaruan terjadwal otomatis belum ada.

| Tabel | Kolom |
| --- | --- |
| layanan | kode, nama, status |
| insiden | nomor, tgl, nama, layanan_id, dampak, status |

- **Alur status:** Insiden: Investigasi → Perbaikan → Selesai

- **Kolom hitung:** Insiden = jumlah baris pada insiden.

- **Dokumen cetak:** Bukti Insiden.

- **Laporan:** Insiden per Bulan, Rekap Insiden per Layanan.

### F.114 Survey dan Form Builder

**Folder:** survey-form-builder. Daftar survei, respons masuk, validasi, dan rekap skor per survei. Pembuat pertanyaan dinamis belum ada di kit.

| Tabel | Kolom |
| --- | --- |
| survei | kode, nama, status |
| responden | nomor, tgl, nama, survei_id, skor, status |

- **Alur status:** Responden: Masuk → Valid

- **Kolom hitung:** Responden = jumlah baris pada responden.

- **Dokumen cetak:** Bukti Responden.

- **Laporan:** Responden per Bulan, Rekap Responden per Survei.

### F.115 Tambang dan Energi

**Folder:** tambang-energi. Blok tambang per komoditas, produksi dan pengangkutan, serta biaya operasional.

| Tabel | Kolom |
| --- | --- |
| komoditas | kode, nama, status |
| blok | kode, nama, komoditas_id, lokasi, status |
| produksi | nomor, tgl, nama, blok_id, jenis, biaya, status |

- **Alur status:** Produksi: Direncanakan → Berjalan → Selesai

- **Kolom hitung:** Produksi = jumlah baris pada produksi.

- **Dokumen cetak:** Bukti Produksi.

- **Laporan:** Produksi per Bulan, Rekap Produksi per Blok.

### F.116 Tiket

**Folder:** tiket-acara. Acara, pembeli, pemesanan tiket, pembayaran, dan kehadiran.

| Tabel | Kolom |
| --- | --- |
| acara | kode, nama, kapasitas, tarif, status |
| pembeli | kode, nama, telepon, status |
| tiket | nomor, tgl, nama, pembeli_id, acara_id, lembar, tarif, status |

- **Alur status:** Tiket: Dipesan → Dibayar → Hadir → Batal

- **Kolom hitung:** Biaya = lembar × tarif; Tiket = jumlah baris pada tiket; Tiket = jumlah baris pada tiket.

- **Dokumen cetak:** Bukti Tiket.

- **Laporan:** Tiket per Bulan, Rekap Tiket per Pembeli.

### F.117 To-Do Pribadi

**Folder:** todo-pribadi. Catat proyek dan tugas pribadi, ubah status dari Baru sampai Selesai, dan lihat ringkasan di dashboard.

| Tabel | Kolom |
| --- | --- |
| proyek | kode, nama, status |
| tugas | nomor, nama, proyek_id, tenggat, prioritas, status |

- **Alur status:** Tugas: Baru → Dikerjakan → Selesai

- **Kolom hitung:** Tugas = jumlah baris pada tugas.

- **Dokumen cetak:** Bukti Tugas.

- **Laporan:** Tugas per Bulan, Rekap Tugas per Proyek.

### F.118 Wisata, Tour dan Travel Booking

**Folder:** tour-travel. Paket wisata, peserta, booking per orang, pembayaran, dan keberangkatan.

| Tabel | Kolom |
| --- | --- |
| paket | kode, nama, kapasitas, tarif, status |
| peserta | kode, nama, telepon, status |
| booking | nomor, tgl, nama, peserta_id, paket_id, orang, tarif, status |

- **Alur status:** Booking: Dipesan → Dibayar → Berangkat → Batal

- **Kolom hitung:** Biaya = orang × tarif; Booking = jumlah baris pada booking; Booking = jumlah baris pada booking.

- **Dokumen cetak:** Bukti Booking.

- **Laporan:** Booking per Bulan, Rekap Booking per Peserta.

### F.119 Transportasi Publik

**Folder:** transportasi-publik. Rute, penumpang, dan tiket per kursi. Pelacakan real-time belum ada.

| Tabel | Kolom |
| --- | --- |
| rute | kode, nama, kapasitas, tarif, status |
| penumpang | kode, nama, telepon, status |
| tiket | nomor, tgl, nama, penumpang_id, rute_id, kursi, tarif, status |

- **Alur status:** Tiket: Dipesan → Dibayar → Naik → Batal

- **Kolom hitung:** Biaya = kursi × tarif; Tiket = jumlah baris pada tiket; Tiket = jumlah baris pada tiket.

- **Dokumen cetak:** Bukti Tiket.

- **Laporan:** Tiket per Bulan, Rekap Tiket per Penumpang.

### F.120 Travel Planner

**Folder:** travel-planner. Susun rencana perjalanan, destinasi, dan pengeluaran selama perjalanan.

| Tabel | Kolom |
| --- | --- |
| destinasi | kode, nama, kota, status |
| perjalanan | nomor, tgl, nama, destinasi_id, anggaran, status |
| pengeluaran | perjalanan_id, nama, jumlah, harga |

- **Alur status:** Perjalanan: Rencana → Berangkat → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pengeluaran pada pengeluaran; Perjalanan = jumlah baris pada perjalanan.

- **Dokumen cetak:** Bukti Perjalanan.

- **Laporan:** Perjalanan per Bulan, Rekap Perjalanan per Destinasi.

### F.121 Manajemen Uji Klinis (Pencatat)

**Folder:** uji-klinis. Studi, subjek, dan kunjungan protokol. Kepatuhan regulasi uji klinis tidak dimodelkan; data contoh fiktif.

| Tabel | Kolom |
| --- | --- |
| studi | kode, nama, status |
| subjek | kode, nama, studi_id, telepon, alamat, status |
| kunjungan | nomor, tgl, nama, subjek_id, jenis, skor, status |

- **Alur status:** Kunjungan: Dijadwalkan → Selesai

- **Kolom hitung:** Kunjungan = jumlah baris pada kunjungan.

- **Dokumen cetak:** Bukti Kunjungan.

- **Laporan:** Kunjungan per Bulan, Rekap Kunjungan per Subjek.

### F.122 Manajemen Vendor dan Procurement

**Folder:** vendor-procurement. Vendor, barang, dan pembelian dengan persetujuan sampai diterima.

| Tabel | Kolom |
| --- | --- |
| vendor | kode, nama, telepon, status |
| barang | kode, nama, satuan, harga, status |
| pembelian | nomor, tgl, nama, vendor_id, status |
| pembelian_item | pembelian_id, barang_id, jumlah, harga |

- **Alur status:** Pembelian: Draft → Disetujui → Diterima

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_pembelian_item pada pembelian_item; Pembelian = jumlah baris pada pembelian; Rincian pembelian = jumlah baris pada pembelian_item.

- **Dokumen cetak:** Bukti Pembelian.

- **Laporan:** Pembelian per Bulan, Rekap Pembelian per Vendor.

### F.123 Website Builder (Konten Halaman)

**Folder:** website-builder. Situs, halaman, dan blok konten dalam bentuk daftar. Editor seret-dan-lepas belum ada.

| Tabel | Kolom |
| --- | --- |
| situs | kode, nama, status |
| halaman | nomor, tgl, nama, penulis, situs_id, status |
| blok | halaman_id, tgl, oleh, isi |

- **Alur status:** Halaman: Draf → Terbit

- **Kolom hitung:** Halaman = jumlah baris pada halaman.

- **Dokumen cetak:** Bukti Halaman.

- **Laporan:** Halaman per Bulan, Rekap Halaman per Situs.

### F.124 Wedding dan Event Planner

**Folder:** wedding-planner. Rencanakan acara, pilih vendor, dan hitung total biaya rencana.

| Tabel | Kolom |
| --- | --- |
| vendor | kode, nama, jenis, telepon, status |
| acara | nomor, tgl, nama, klien, lokasi, status |
| rencana | acara_id, vendor_id, jumlah, harga |

- **Alur status:** Acara: Perencanaan → Persiapan → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_rencana pada rencana; Rencana vendor = jumlah baris pada rencana.

- **Dokumen cetak:** Bukti Acara.

- **Laporan:** Acara per Bulan, Rekap Acara per Status.

### F.125 Wiki dan Knowledge Base

**Folder:** wiki-knowledge-base. Halaman pengetahuan per ruang dengan riwayat revisi dan status terbit.

| Tabel | Kolom |
| --- | --- |
| ruang | kode, nama, status |
| halaman | nomor, tgl, nama, penulis, ruang_id, status |
| revisi | halaman_id, tgl, oleh, isi |

- **Alur status:** Halaman: Draf → Review → Terbit

- **Kolom hitung:** Halaman = jumlah baris pada halaman.

- **Dokumen cetak:** Bukti Halaman.

- **Laporan:** Halaman per Bulan, Rekap Halaman per Ruang.

### F.126 Manajemen Gudang (WMS)

**Folder:** wms-gudang. Barang dan gudang, mutasi masuk dan keluar beralur persetujuan, serta nilai stok.

| Tabel | Kolom |
| --- | --- |
| gudang | kode, nama, telepon, status |
| barang | kode, nama, satuan, stok, harga, status |
| mutasi | nomor, tgl, nama, gudang_id, status |
| mutasi_item | mutasi_id, barang_id, jumlah, harga |

- **Alur status:** Mutasi: Draft → Disetujui → Selesai

- **Kolom hitung:** Subtotal = jumlah × harga; Total = jumlah #jml_mutasi_item pada mutasi_item; Mutasi = jumlah baris pada mutasi; Rincian mutasi = jumlah baris pada mutasi_item.

- **Dokumen cetak:** Bukti Mutasi.

- **Laporan:** Mutasi per Bulan, Rekap Mutasi per Gudang.

### F.127 Zakat, Infaq dan Wakaf

**Folder:** zakat-infaq-wakaf. Muzaki per program, penerimaan zakat, infaq, wakaf, dan penyalurannya.

| Tabel | Kolom |
| --- | --- |
| program | kode, nama, status |
| muzaki | kode, nama, program_id, telepon, alamat, status |
| penerimaan | nomor, tgl, nama, muzaki_id, jenis, nominal, status |

- **Alur status:** Penerimaan: Diterima → Disalurkan

- **Kolom hitung:** Penerimaan = jumlah baris pada penerimaan.

- **Dokumen cetak:** Bukti Penerimaan.

- **Laporan:** Penerimaan per Bulan, Rekap Penerimaan per Muzaki.

## Glosarium

| Istilah | Arti dalam buku ini |
| --- | --- |
| Ancaman validitas | Hal yang dapat melemahkan kepercayaan pada kesimpulan penelitian |
| Artefak | Hasil rancangan yang dapat diperiksa: kode, konfigurasi, model, data |
| Baseline | Kondisi atau sistem pembanding |
| Checksum | Sidik berkas untuk memastikan isi tidak berubah |
| Concept DOI | DOI yang mewakili seluruh versi suatu artefak |
| CRediT | Taksonomi peran kontributor |
| DOI | Pengenal persisten objek digital |
| Hash commit | Pengenal unik satu keadaan kode pada Git |
| Kit | CSS dan JavaScript bersama yang dipakai semua template |
| localStorage | Penyimpanan data di peramban per asal (origin) |
| PWA | Aplikasi web yang dapat dipasang dan, dengan service worker, dibuka offline |
| Service worker | Skrip peramban yang mengelola permintaan jaringan dan cache |
| SUS | System Usability Scale |
| Template | Artefak awal siap adaptasi |
| Version DOI | DOI untuk satu rilis tertentu |
| Within-subject | Desain ketika setiap partisipan menjalani semua kondisi |

## Daftar Pustaka

Bangor, A., Kortum, P. T., & Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. *International Journal of Human-Computer Interaction, 24*(6), 574–594. https://doi.org/10.1080/10447310802205776

Brooke, J. (1996). SUS: A “quick and dirty” usability scale. Dalam P. W. Jordan, B. Thomas, B. A. Weerdmeester, & A. L. McClelland (Ed.), *Usability evaluation in industry* (hlm. 189–194). Taylor & Francis.

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. *MIS Quarterly, 28*(1), 75–105.

Jones, M., Bradley, J., & Sakimura, N. (2015). *JSON Web Token (JWT)* (RFC 7519). IETF. https://doi.org/10.17487/RFC7519

Krueger, C. W. (1992). Software reuse. *ACM Computing Surveys, 24*(2), 131–183. https://doi.org/10.1145/130844.130856

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77. https://doi.org/10.2753/MIS0742-1222240302

Republik Indonesia. (2021). *Peraturan Menteri Pendidikan, Kebudayaan, Riset, dan Teknologi Nomor 39 Tahun 2021 tentang Integritas Akademik dalam Menghasilkan Karya Ilmiah*.

Republik Indonesia. (2022). *Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi*.

Runeson, P., & Höst, M. (2009). Guidelines for conducting and reporting case study research in software engineering. *Empirical Software Engineering, 14*(2), 131–164. https://doi.org/10.1007/s10664-008-9102-8

Sakimura, N., Bradley, J., & Agarwal, N. (2015). *Proof Key for Code Exchange by OAuth Public Clients* (RFC 7636). IETF. https://doi.org/10.17487/RFC7636

Sakimura, N., Bradley, J., Jones, M., de Medeiros, B., & Mortimore, C. (2023). *OpenID Connect Core 1.0 incorporating errata set 2*. OpenID Foundation. https://openid.net/specs/openid-connect-core-1_0.html

Sismadi, W. (2024). *Pengembangan aplikasi web modern dengan DonatJS: Panduan lengkap menggunakan pola MVC*. P4I.

Sismadi, W., Darmawan, I., Wahyudi, W., & Nicolas, P. P. (2021). Implementasi pengembangan aplikasi ujian online menggunakan KTUPAD MVC framework. *Jurnal Ekonomi Manajemen Sistem Informasi, 2*(4), 433–446. https://doi.org/10.31933/jemsi.v2i4.437

Sismadi, W., Martono, B. A., Susanto, Y., & Muzaeni, A. (2025a). Perbandingan performa framework MVC dalam sistem kehadiran berbasis pengenalan wajah. *EDUTECH: Jurnal Inovasi Pendidikan Berbantuan Teknologi, 5*(1), 1–7. https://doi.org/10.51878/edutech.v5i1.4405

Sismadi, W., Martono, B. A., Hartini, E. F., & Putri, D. W. (2025b). Implementasi arsitektur microservice pada aplikasi bank sampah digital berbasis DonatJS. *Cendekia: Jurnal Ilmu Pengetahuan, 5*(4), 1874–1882. https://doi.org/10.51878/cendekia.v5i4.7140

Sismadi, W., Riadi, I., & Murinto. (2026). Penerapan presensi daring berbasis WebAssembly dan microservices untuk pengenalan wajah pada learning management system. *EDUTECH: Jurnal Inovasi Pendidikan Berbantuan Teknologi, 6*(2), 318–331. https://doi.org/10.51878/edutech.v6i2.9474

Sismadi, W. (2026). *Template aplikasi web DonatJS*. https://app.donat.id (diakses 27 Desember 2026).

Smith, A. M., Katz, D. S., Niemeyer, K. E., & FORCE11 Software Citation Working Group. (2016). Software citation principles. *PeerJ Computer Science, 2*, e86. https://doi.org/10.7717/peerj-cs.86

## Tentang Penulis

Wawan Sismadi, S.Kom., M.Kom. (NIDN 0316087708) adalah dosen Informatika Universitas IPWIJA, mahasiswa doktoral Informatika Universitas Ahmad Dahlan, asesor kompetensi BNSP, dan pemilik PT Sismadi Langit Solusi. Ia aktif dalam pengembangan web sejak 2006 dan merupakan pencipta DonatJS.

## Sinopsis

Bagaimana menulis karya ilmiah yang jujur ketika aplikasinya dibangun dari template? Buku ini memandu mahasiswa dan dosen menggunakan 127 template DonatJS sebagai artefak awal penelitian: merumuskan masalah sesuai jenjang, memisahkan bagian bawaan dari kontribusi baru, memilih metode evaluasi, menyitasi perangkat lunak, dan menyusun paket replikasi. Disertai contoh rancangan penelitian, daftar periksa pra-submit, serta pembahasan terbuka tentang batas aplikasi tanpa server dan konflik kepentingan.
