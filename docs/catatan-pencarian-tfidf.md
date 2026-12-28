# Cara Kerja Pencarian TF-IDF dan Validasi

Dokumen ini menjelaskan apa yang sebenarnya dilakukan `scripts/lore_search.py`: bagaimana
berkas `docs/*.md` dipotong, dibobot, dicari, dan divalidasi. Semua perilaku di bawah
bersumber dari kode skrip tersebut, bukan asumsi.

## Ringkasan alur

1. Semua berkas `docs/**/*.md` dibaca (urut stabil berdasarkan path).
2. Tiap berkas dipotong per heading H1-H3 menjadi "bagian".
3. Bagian yang lebih pendek dari **40 karakter** dibuang.
4. Setiap bagian di-tokenisasi (huruf kecil, hanya huruf/angka) lalu dihitung TF-IDF-nya.
5. Skor tiap bagian dijumlahkan per kata kunci query, diurutkan menurun, diambil `k` teratas.

## Komponen utama

| Komponen | Nilai di kode | Arti |
|---|---|---|
| `DOCS` | `docs/` | Akar pencarian, rekursif `*.md` |
| `MIN_SECTION_CHARS` | `40` | Bagian lebih pendek dari ini diabaikan |
| `TOKEN_RE` | `[a-z0-9]+` | Pemecah token setelah `lower()` |
| `HEADING_RE` | `^#{1,3}\s+(.+)$` | Pengenal heading H1-H3 |
| `idf` | `log(1 + n / (1 + df))` | Bobot kata: makin langka makin besar |
| Skor bagian | `Σ (tf / total_token) × idf` | Bobot term frequency dinormalisasi panjang bagian |

## Contoh perhitungan

```python
import math
import re
from collections import Counter

bagian = "Stigmata adalah perlengkapan karakter dengan slot atas, tengah, bawah."
query = "stigmata"

tokens = Counter(re.findall(r"[a-z0-9]+", bagian.lower()))
total = sum(tokens.values())          # panjang bagian
df = 1                               # misal term hanya muncul di 1 dari n bagian
n = 6                                # jumlah bagian

idf = math.log(1 + n / (1 + df))      # ~1.946
skor = (tokens["stigmata"] / total) * idf
print(round(skor, 6))
```

Skor per bagian lalu dijumlahkan bila query berisi beberapa kata (misalnya
`"hubungan antar karakter"`), sehingga bagian yang memuat lebih banyak kata kunci
cenderung muncul lebih dulu.

## Keluaran nyata

```text
$ python scripts/lore_search.py "stigmata" -k 5
0.1204  docs/stigmata-primer.md · Tentang
0.1062  docs/stigmata-primer.md · Checklist Pemilihan Stigmata
0.0803  docs/stigmata-primer.md · Catatan
0.0573  docs/stigmata-primer.md · Contoh Konfigurasi
0.0415  docs/stigmata-primer.md · Tabel Jenis Stigmata
```

## Mode validasi (`--validate`)

Mode ini tidak mencari, melainkan memeriksa format setiap berkas markdown:

| Pemeriksaan | Kondisi gagal |
|---|---|
| Heading pembuka | Berkas tidak diawali `#` (setelah spasi kosong) |
| Code fence | Jumlah ` ``` ` ganjil (tidak berpasangan) |
| Baris tabel | Baris diawali `|` tetapi jumlah `|` kurang dari 2 |
| Panjang baris | Satu baris lebih dari 400 karakter |

```text
$ python scripts/lore_search.py --validate
OK - 6 berkas markdown lolos validasi
```

Kode keluar: `0` bila bersih, `1` bila ada temuan, sehingga bisa langsung dipakai di CI.

## Checklist sebelum menambah berkas lore

- [ ] Berkas diawali heading H1 (`# Judul`).
- [ ] Setiap code fence `` ``` `` berpasangan (buka-tutup).
- [ ] Baris tabel diawali `|`, punya minimal dua `|`, dan header dipisah baris `|---|`.
- [ ] Tidak ada baris melebihi 400 karakter (pecah kalimat atau tabel).
- [ ] Bagian bernilai penting lebih dari 40 karakter agar ikut terindeks pencarian.
- [ ] Jalankan `python scripts/lore_search.py --validate` sebelum commit.
- [ ] Coba cari kata kunci baru dengan `-k 5` untuk memastikan bagian Anda muncul.
