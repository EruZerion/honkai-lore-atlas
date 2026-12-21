# 🛠️ Skrip

Utilitas baris perintah untuk merawat dan menelusuri Honkai Lore Atlas. Semua tanpa dependensi eksternal (Python 3.9+).

## `lore_index.py` - indeks tabel Markdown

Membaca baris tabel `| Era | Kejadian | Tokoh | Sumber |` dari berkas catatan lalu meringkasnya.

```bash
python scripts/lore_index.py docs/kejadian-besar.md
```

## `lore_search.py` - pencarian teks & validasi

Pencarian berbobot **TF-IDF** di seluruh `docs/*.md`, dipotong per heading.

```bash
python scripts/lore_search.py "stigmata" -k 5
python scripts/lore_search.py "hubungan antar karakter"
python scripts/lore_search.py --validate
```

Contoh keluaran:

```
0.5490  docs/stigmata-primer.md · Tabel Jenis Stigmata
0.5288  docs/stigmata-primer.md · Tentang
```

`--validate` memeriksa: berkas diawali heading H1, code fence berpasangan, baris tabel tidak rusak, dan baris tidak lebih dari 400 karakter.

## Uji

```bash
python -m unittest discover tests
```
