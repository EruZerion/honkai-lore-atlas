# Catatan: Relasi Karakter

## Penjelasan
Atlas lore mencatat hubungan antar karakter: sekutu, musuh, atau komplikasi. Setiap hubungan dilengkapi jenis dan sumber kanon agar konsisten saat ditambahkan entri baru.

## Tabel Relasi

| Karakter A | Karakter B | Jenis Hubungan | Sumber |
|---|---|---|---|
| Elysia | Fu Hua | Sekutu | Lore utama |
| Seele | Welt | Teman | Cerita pengasingan |
| Kafka | Welt | Musuh | Arc sisa |

## Contoh Data (JSON)

```json
{
  "karakter": "EruZerion",
  "relasi": [
    {"target": "Fu Hua", "jenis": "sekutu", "sumber": "lore utama"}
  ]
}
```
