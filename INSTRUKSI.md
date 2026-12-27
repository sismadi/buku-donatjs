# INSTRUKSI — Buku Referensi DonatJS (untuk sesi lanjutan)

Baca berkas ini lalu STATUS.md sebelum mengubah apa pun.

## Proyek
- Judul: Rekayasa Karya Ilmiah Berbasis Artefak Zero-Dependency: Panduan Penulisan Akademik dengan 127 Template Aplikasi DonatJS
- Penulis: Wawan Sismadi, S.Kom., M.Kom.
- Tujuan: naskah lengkap untuk direview, lalu diajukan ISBN lewat penerbit
- Naskah (sumber utama): berkas .md di akar repositori ini.
- Versi lama di https://claude.ai/artifact/5vomVCackoJ384BF4PJAHM belum disamakan. Jangan menimpa repositori dengan versi itu.

## Cara kerja
- Balas dalam Bahasa Indonesia, ringkas.
- Edit terarah pada bagian terkait. Jangan tulis ulang seluruh naskah.
- Jangan mengarang rujukan, DOI, ORCID, data, atau nomor. Nyatakan yang belum diverifikasi.
- Cocokkan klaim fitur dengan kode di repositori, bukan cuplikan pencarian lama.
- Bedakan "sudah ada", "opsional/demo", dan "rencana".

## Sumber kode
- https://github.com/sismadi/donatjs-app.git (127 template)
- https://github.com/sismadi/donatjs-kit.git (kit bersama)
- https://github.com/sismadi/donatjs-sso.git (portal SSO)
- https://app.donat.id (katalog) dan https://niaga.donat.id
- Kit punya INSTRUKSI.md sendiri. Jangan menimpanya dengan berkas ini.

## Aturan klaim
- "127" tetap. SSO bukan aplikasi ke-128.
- Offline: setelah satu kali kunjungan online (PWA). Belum diuji di perangkat.
- Login/SSO: opsional dan setara demo; token tidak bertanda tangan; hak akses hanya di peramban. Belum aktif di 127 template.
- Server SSO dan login berbasis peran pada template: usulan, belum diimplementasikan.
- Notifikasi: di dalam aplikasi saja. Belum ada push dari service worker atau Web Push.
- Paten S00202603129: tulis "permohonan" sampai ada bukti diberi paten.
- 11 kelompok katalog adalah susunan penulis, bukan kategori resmi.
- Ungkapkan konflik kepentingan dan bantuan AI. AI bukan penulis.

## Aturan naskah dan berkas terbit
- Perubahan isi dilakukan di .md, lalu disamakan di terbit/ (DOCX dan PDF).
- Skrip perakit tidak disimpan di repositori. DOCX disunting langsung, bukan dibangun ulang penuh dari .md.
- Nomor halaman daftar isi di DOCX berupa teks biasa. Periksa ulang setiap kali tebal berubah.
- Gambar disimpan di gambar/, diberi nomor per bab, dan keterangannya menyebut commit.
- Tangkapan layar harus asli dari aplikasi yang dijalankan. Jangan membuat tampilan tiruan.
- Data rekaan wajib diberi label rekaan di teks dan keterangan.
- Lampiran F diekstrak dari config.js dan berkas data. Ekstrak ulang bila commit template berubah.
