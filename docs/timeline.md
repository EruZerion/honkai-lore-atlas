# Timeline Lore Honkai Impact 3rd

Berkas ini adalah timeline kanonik untuk `scripts/lore_index.py`:

```text
python scripts/lore_index.py docs/timeline.md
```

Format baris yang dikenali: `| Era | Kejadian | Tokoh | Sumber |`.
Kolom sumber wajib diisi agar setiap entri bisa diverifikasi.

## Tabel Timeline

| Era | Kejadian | Tokoh Kunci | Sumber |
|---|---|---|---|
| Perang Honkai Kuno | Pertempuran para Herrscher dengan manusia kuno | Herrscher of the Void | Bab masa lalu |
| Erupsi Kelvin | Kejadian yang mengakibatkan kehilangan banyak korban | Cecilia Shariac, Otto Apocalypse | Manga |
| Penggalian 11482 | Pemberontakan kaum Sirin terhadap Schicksal | Kiana Kaslana, Raiden Mei | Prolog / Chapter 1 |
| Erupsi Kedua (2nd Eruption) | Sirin membinasakan banyak kota dengan Honkai beast | Sirin, Otto Apocalypse | Chapter 9 |

Urutan era di atas mengikuti perkiraan urutan waktu dalam lore; bila ada koreksi urutan, ubah baris tabel sekaligus catat alasannya di commit.

## Contoh Entri Baru

| Era | Kejadian | Tokoh Kunci | Sumber |
|---|---|---|---|
| Erupsi Ketiga | Contoh kejadian baru | (nama lengkap) | (chapter/manga/anime) |

## Checklist Sebelum Menambah Entri

- [ ] Era kejadian sudah jelas (tidak sekadar tahun ambigu)
- [ ] Tokoh ditulis dengan nama lengkap
- [ ] Sumber (chapter/manga/anime) tertulis eksplisit
- [ ] Entri diurutkan sesuai perkiraan urutan waktu
- [ ] Jalankan `python scripts/lore_search.py --validate` untuk cek format tabel

## Contoh Penggunaan Script

```text
$ python scripts/lore_index.py docs/timeline.md
Total entri : 4
Tanpa sumber: 0

Entri per era:
  Erupsi Kedua (2nd Eruption)  1
  Penggalian 11482            1
  Erupsi Kelvin               1
  Perang Honkai Kuno          1
```
