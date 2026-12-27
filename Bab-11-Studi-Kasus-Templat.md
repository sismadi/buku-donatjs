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
