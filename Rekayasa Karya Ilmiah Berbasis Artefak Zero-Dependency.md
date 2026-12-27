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
- Lampiran A. CITATION.cff, Matriks Modifikasi, dan CHANGELOG Riset
- Lampiran B. Daftar Periksa Pra-Submit
- Lampiran C. Katalog 127 Template
- Lampiran D. Instrumen Contoh untuk Studi Antrian
- Lampiran E. Daftar Artefak
- Glosarium
- Daftar Pustaka
- Tentang Penulis
- Sinopsis

## Bab 1. Anatomi Artefak DonatJS dalam Konteks Riset

Setelah membaca bab ini, pembaca diharapkan dapat menjelaskan susunan sebuah template DonatJS, membedakan artefak rekayasa dari sistem produksi, dan menyatakan batas arsitektur secara tepat.

### 1.1 Katalog sebagai titik awal

Katalog di app.donat.id memuat 127 aplikasi dalam sebelas bidang, mulai dari kasir, antrean, dan perpustakaan hingga klinik, sekolah, dan desa. Setiap aplikasi menyediakan alur kerja yang lazim: tabel dengan pencarian dan filter, formulir tambah-ubah-hapus, perpindahan status, cetak, laporan dan dasbor, serta ekspor dan impor CSV.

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

### 7.1 Operasional harian dan jasa

**Contoh template:** Antrian. **Tabel:** layanan, loket, tiket. **Alur status:** Menunggu → Dipanggil → Selesai.

- **Arah S1:** Adaptasi alur satu loket dan uji tugas.
- **Arah S2:** Perbandingan dengan pencatatan kertas pada tugas rekap.
- **Ukuran:** Waktu rekap, kesalahan status, tiket terlewat.
- **Perhatikan:** Template lain: Kasir (penjualan: Draft → Dibayar → Selesai) dan Helpdesk (tiket: Baru → Diproses → Selesai). Layar antrean di perangkat lain tidak tersinkron.

### 7.2 Niaga dan perdagangan

**Contoh template:** Marketplace. **Tabel:** pembeli, produk, penjual, pesanan, pesanan_item. **Alur status:** Baru → Dibayar → Dikirim → Selesai.

- **Arah S1:** Adaptasi pencatatan pesanan satu usaha.
- **Arah S2:** Akurasi rekap dibanding cara yang berjalan.
- **Ukuran:** Selisih total, waktu rekap, integritas CSV.
- **Perhatikan:** Status Dibayar diisi pengguna, bukan hasil konfirmasi pembayaran. Pada WMS (mutasi: Draft → Disetujui → Selesai), stok tidak berubah otomatis.

### 7.3 Keuangan

**Contoh template:** Keuangan dan Akuntansi. **Tabel:** akun, jurnal, jurnal_item. **Alur status:** Draft → Posting.

- **Arah S1:** Pencatatan jurnal dengan data fiktif.
- **Arah S2:** Kemampuan pengguna menemukan selisih debit dan kredit.
- **Ukuran:** Selisih terdeteksi, kesalahan entri, waktu koreksi.
- **Perhatikan:** Template menghitung Selisih, tetapi peneliti harus menguji apakah jurnal tidak seimbang masih dapat diposting.

### 7.4 Pemesanan, jadwal, dan perjalanan

**Contoh template:** Reservasi Hotel. **Tabel:** kamar, tamu, reservasi. **Alur status:** Dipesan → Checkin → Checkout → Batal.

- **Arah S1:** Alur pemesanan satu penginapan kecil.
- **Arah S2:** Perancangan dan uji aturan pencegahan bentrok.
- **Ukuran:** Bentrok lolos, waktu pencarian slot, kesalahan status.
- **Perhatikan:** Kit tidak memuat pemeriksaan bentrok jadwal; bila dibuat, itu kontribusi peneliti. Lihat 7.12 tentang status Batal.

### 7.5 Pendidikan dan riset

**Contoh template:** CBT dan Ujian Online. **Tabel:** ujian, peserta, hasil. **Alur status:** Terdaftar → Dinilai.

- **Arah S1:** Administrasi ujian latihan.
- **Arah S2:** Kegunaan pada perangkat berspesifikasi rendah.
- **Ukuran:** Tugas selesai, waktu muat, hambatan aksesibilitas.
- **Perhatikan:** Template ini mencatat hasil. Untuk ujian resmi diperlukan server, identitas yang sah, dan pengamanan soal.

### 7.6 Pemerintahan dan administrasi

**Contoh template:** Perizinan Online. **Tabel:** jenis, permohonan, tindak_permohonan. **Alur status:** Diajukan → Verifikasi → Terbit.

- **Arah S1:** Penelusuran status permohonan di satu meja layanan.
- **Arah S2:** Perbandingan keterlacakan dengan buku agenda.
- **Ukuran:** Waktu menemukan berkas, status keliru, tindak lanjut hilang.
- **Perhatikan:** Pemohon tidak dapat memantau dari perangkatnya sendiri karena data tidak tersinkron.

### 7.7 Kesehatan, SDM, dan sosial

**Contoh template:** Rekam Medis (Pencatat). **Tabel:** poli, pasien, kunjungan, tindakan. **Alur status:** Dicatat → Dibayar.

- **Arah S1:** Uji alur pencatatan dengan pasien fiktif.
- **Arah S2:** Kajian pemahaman privasi dan rancangan kontrol akses.
- **Ukuran:** Kesalahan entri, temuan model ancaman.
- **Perhatikan:** Jangan memakai data pasien nyata. Data kesehatan memerlukan persetujuan etik dan pengamanan di server.

### 7.8 Aset, industri, dan lingkungan

**Contoh template:** Manajemen Aset. **Tabel:** kategori, aset, pemeliharaan. **Alur status:** Direncanakan → Berjalan → Selesai.

- **Arah S1:** Pencatatan pemeliharaan satu unit kerja.
- **Arah S2:** Pengaruh pencatatan terhadap kepatuhan jadwal.
- **Ukuran:** Kelengkapan catatan, pemeliharaan terlambat.
- **Perhatikan:** Perubahan kepatuhan perlu pengamatan jangka panjang dan data sebelum penerapan.

### 7.9 Komunikasi, konten, dan media

**Contoh template:** CMS. **Tabel:** seksi, artikel, halaman, revisi. **Alur status:** Draf → Review → Terbit.

- **Arah S1:** Alur redaksi tim kecil pada satu perangkat.
- **Arah S2:** Perancangan hak per peran penulis dan penyunting.
- **Ukuran:** Kesalahan tahap, pemahaman peran.
- **Perhatikan:** Tanpa login, siapa pun dapat memajukan status. Template tidak menerbitkan situs publik.

### 7.10 Pribadi, acara, dan utilitas

**Contoh template:** To-Do Pribadi. **Tabel:** proyek, tugas. **Alur status:** Baru → Dikerjakan → Selesai.

- **Arah S1:** Uji kebergunaan awal.
- **Arah S2:** Studi pemakaian berulang selama beberapa minggu.
- **Ukuran:** Retensi, frekuensi pakai, alasan berhenti.
- **Perhatikan:** Data hilang bila penyimpanan peramban dibersihkan; antisipasi dalam desain studi jangka panjang.

### 7.11 Teknologi dan pemantauan

**Contoh template:** Status Page dan Insiden. **Tabel:** layanan, insiden. **Alur status:** Investigasi → Perbaikan → Selesai.

- **Arah S1:** Pencatatan insiden manual.
- **Arah S2:** Perancangan pengumpulan data otomatis lalu perbandingannya.
- **Ukuran:** Waktu pencatatan, insiden terlewat.
- **Perhatikan:** Semua data diisi manual; jangan menyebutnya pemantauan real-time.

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

### 11.3 Kasus 2: Keuangan dan Akuntansi

**Konteks.** Usaha kecil mencatat jurnal berpasangan.

**Deklarasi.** Entitas akun, jurnal, dan baris jurnal. Status: Draft dan Posting. Mesin menghitung total debit, total kredit, selisih, dan banyaknya baris per akun. Keluaran berupa bukti jurnal. Templat menyatakan sendiri bahwa laporan keuangan formal belum ada.

**Temuan pembacaan.**

1. Selisih ditampilkan, tetapi konfigurasi tidak memuat aturan yang melarang posting jurnal tidak seimbang.
2. Indikator "Total Jurnal" menjumlahkan debit tanpa menyaring status, sehingga Draft ikut terhitung.
3. Tidak ada deklarasi buku besar, neraca saldo, atau penutupan periode.

**Pertanyaan penelitian.** Apakah menampilkan selisih saja cukup untuk mencegah pengguna memposting jurnal yang tidak seimbang?

**Rancangan uji.** Sisipkan beberapa jurnal tidak seimbang dalam tugas entri. Ukur berapa yang tetap diposting. Bandingkan dengan versi yang mencegah posting. Versi pencegah memerlukan perluasan kit dan dicatat sebagai kontribusi peneliti.

### 11.4 Kasus 3: Perpustakaan

**Konteks.** Perpustakaan kecil mencatat koleksi, anggota, dan sirkulasi.

**Deklarasi.** Entitas kategori, buku, anggota, peminjaman, dan item peminjaman. Status: Dipinjam dan Dikembalikan. Mesin menghitung jumlah buku per peminjaman. Keluaran berupa bukti peminjaman, rekap koleksi, dan laporan bulanan.

**Temuan pembacaan.**

1. Denda merupakan kolom isian, bukan hitungan dari tanggal jatuh tempo.
2. Indikator "Belum Kembali" menghitung semua peminjaman berstatus Dipinjam, tanpa memisahkan yang terlambat.
3. Konfigurasi tidak memuat perubahan stok saat buku dipinjam atau dikembalikan.

**Pertanyaan penelitian.** Berapa galat yang timbul bila petugas menghitung denda dan ketersediaan buku secara manual?

**Rancangan uji.** Sediakan skenario peminjaman dengan tanggal dan aturan denda tertulis. Ukur ketepatan denda, ketepatan jawaban "apakah buku tersedia", dan waktu penyelesaian.

### 11.5 Analisis lintas kasus

| Aspek | Kasir | Keuangan | Perpustakaan |
| --- | --- | --- | --- |
| Alur status | 3 tahap | 2 tahap | 2 tahap |
| Hitungan mesin | Perkalian, jumlah, selisih | Jumlah, selisih, cacah | Jumlah |
| Efek antartabel | Stok tidak berubah | Saldo akun tidak dideklarasikan | Stok tidak berubah |
| Aturan validasi domain | Tidak dideklarasikan | Tidak dideklarasikan | Tidak dideklarasikan |

Pola yang muncul: templat menyatakan **apa yang dicatat** dengan ringkas, tetapi **aturan yang harus dipatuhi** belum dapat dinyatakan lewat konfigurasi. Ini dugaan dari tiga kasus yang dipilih secara sengaja, sehingga belum dapat digeneralisasi ke 127 templat.

Dugaan tersebut menghasilkan satu agenda rekayasa dan penelitian: merancang aturan deklaratif, misalnya syarat sebelum status berubah dan efek terhadap tabel lain, lalu menguji apakah galat turun tanpa membuat konfigurasi terlalu sulit dibaca.

### 11.6 Latihan

Pilih satu templat lain. Isi tabel pada 11.1, tulis tiga temuan pembacaan, buktikan satu temuan lewat pengujian di peramban, lalu laporkan apakah dugaan awal Anda benar.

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
