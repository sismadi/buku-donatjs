#!/usr/bin/env python3
"""Gabungkan draf tambahan ke naskah. Naskah asli tidak diubah.
Pakai: python3 gabung.py "naskah.md"   (draf berada di folder yang sama dengan skrip)"""
import re, sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit(__doc__)
sumber = Path(sys.argv[1])
folder = Path(__file__).resolve().parent
baca = lambda p: p.read_text(encoding="utf-8").replace("\r\n", "\n")
teks = baca(sumber)

def batas(judul):
    """Posisi awal dan akhir bagian '## judul...' di naskah."""
    m = re.search(rf"^## {re.escape(judul)}.*$", teks, re.M)
    if not m:
        sys.exit(f"Bagian tidak ditemukan: {judul}")
    n = re.compile(r"^## ", re.M).search(teks, m.end())
    return m.start(), n.start() if n else len(teks)

def sisip(pos, isi):
    global teks
    teks = teks[:pos] + isi.strip() + "\n\n" + teks[pos:]

def bagian(isi):
    """Pecah berkas draf per judul '## ' (di luar blok kode tetap aman untuk draf ini)."""
    hasil = {}
    for blok in re.split(r"^(?=## )", isi, flags=re.M)[1:]:
        kepala, _, badan = blok.partition("\n")
        hasil[kepala[3:].strip()] = badan.strip()
    return hasil

if "### 2.6 " in teks or "## Lampiran D" in teks:
    sys.exit("Naskah ini tampaknya sudah digabung.")

for berkas in ("Bab-2-3-5-tambahan.md", "Bab-4-6-7-tambahan.md"):
    for judul, badan in bagian(baca(folder / berkas)).items():
        bab = judul.split(" (")[0]          # "Bab 2"
        sisip(batas(bab + ".")[1], badan)

lamp = baca(folder / "Lampiran-D-instrumen.md").replace(" (draf untuk direview)", "").strip()
lamp = re.sub(r"^(#+) ", r"#\1 ", lamp, flags=re.M)
sisip(batas("Glosarium")[0], lamp)
teks = re.sub(r"^(- Lampiran C\..*)$", r"\1\n- Lampiran D. Instrumen Contoh untuk Studi Antrian", teks, count=1, flags=re.M)

baru = bagian(baca(folder / "Daftar-Pustaka-dan-Glosarium.md"))
baris = [b for b in baru["Glosarium (tambahan)"].split("\n") if b.startswith("|")][2:]
awal, akhir = batas("Glosarium")
glos = teks[awal:akhir].rstrip().split("\n")
tabel = [b for b in glos if b.startswith("|")]
isi = sorted(tabel[2:] + baris, key=lambda b: b.split("|")[1].strip().lower())
kepala = glos[:glos.index(tabel[0])]
teks = teks[:awal] + "\n".join(kepala + tabel[:2] + isi) + "\n\n" + teks[akhir:]

awal, akhir = batas("Daftar Pustaka")
teks = teks[:awal] + "## Daftar Pustaka\n\n" + baru["Daftar Pustaka"] + "\n\n" + teks[akhir:]

keluar = sumber.with_name(sumber.stem + " - gabungan.md")
keluar.write_text(teks, encoding="utf-8")
print("Tersimpan:", keluar, "| jumlah kata:", len(teks.split()))
