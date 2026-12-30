# Indeks Tabel Lore dengan `lore_index.py`

`scripts/lore_index.py` membaca **satu** berkas Markdown dan meringkas setiap baris
tabel empat kolom sebagai satu entri lore: era, kejadian, tokoh, dan sumber.
Dokumen ini menjelaskan format yang dikenali, contoh keluaran nyata, dan batasan
yang perlu diketahui sebelum memakai ringkasannya.

## Format baris yang dikenali

Pola yang dipakai adalah
`^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|`:

| Kolom | Nama kunci | Isi yang diharapkan |
|---|---|---|
| 1 | `era` | era atau tanggal kejadian |
| 2 | `kejadian` | peristiwa yang dicatat |
| 3 | `tokoh` | karakter / organisasi yang terlibat |
| 4 | `sumber` | chapter, manga, anime, atau event |

Baris pemisah tabel (`|---|---|---|---|`) dilewati karena seluruh isi kolom pertamanya
hanya karakter `-` / `:`. Baris header juga dilewati **hanya jika** kolom pertamanya
persis `Era` (tanpa membedakan huruf besar/kecil).

## Contoh pemakaian

```bash
python scripts/lore_index.py docs/kejadian-besar.md
```

Keluaran nyata pada berkas tersebut:

```text
Total entri : 8
Tanpa sumber: 0

Entri per era:
  Era / Timeline           1
  Erupsi Kedua (2nd Eruption) 1
  Penggalian 11482         1
  Erupsi Kelvin            1
  Perang Honkai Kuno       1
  Tanggal                  1
  11482                    1
  Erupsi Hexanime          1
```

## Batasan yang perlu diketahui

| Perilaku | Penyebab | Dampak |
|---|---|---|
| Header tabel berjudul `Era / Timeline` ikut dihitung | Filter header hanya mengenali `era` persis | Total entri lebih besar dari jumlah entri sebenarnya |
| Tabel di dalam code fence ikut dihitung | Skrip tidak melacak blok kode berpagar | Header `Tanggal` dan contoh baris di `Contoh Entri Lore` masuk ringkasan |
| Baris dengan lebih dari 4 kolom dipotong | Regex tidak di-anchor di akhir baris | Kolom kelima dan seterusnya diabaikan tanpa peringatan |
| Tanpa argumen path | `len(sys.argv) < 2` | Skrip mencetak contoh pemakaian dan berhenti |

Karena itu, angka `Total entri` sebaiknya dibaca sebagai **jumlah baris tabel yang
cocok**, bukan jumlah entri lore yang sudah tervalidasi.

## Checklist

- [ ] Berkas target berisi tabel dengan tepat empat kolom utama
- [ ] Header tabel pertama ditulis `Era`, atau baris header dihitung manual
- [ ] Tabel contoh di dalam code fence dihitung terpisah dari entri asli
- [ ] Kolom `sumber` terisi agar `Tanpa sumber` tetap 0
- [ ] Angka ringkasan dicocokkan dengan isi berkas, bukan langsung dipercaya
