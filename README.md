# KelanaAI

Aplikasi konsol sederhana untuk mencatat dan menampilkan ringkasan rencana perjalanan.
Pengguna memasukkan tujuan, negara, lama perjalanan, budget, mata uang, dan bulan
keberangkatan; program menampilkannya kembali dalam format ringkasan yang rapi.

## Struktur Proyek

```
kelana-ai/
├── README.md
├── backend/
│   └── main.py
└── frontend/
    └── .gitkeep
```

- `backend/` — logika aplikasi (saat ini berupa aplikasi konsol Python).
- `frontend/` — disiapkan untuk antarmuka web pada tahap berikutnya.

## Menjalankan

Butuh Python 3.8+.

```bash
python backend/main.py
```

## Input

| Variabel       | Tipe    | Contoh     |
| -------------- | ------- | ---------- |
| `destination`  | String  | Japan      |
| `country`      | String  | Japan      |
| `days`         | Integer | 5          |
| `budget`       | Float   | 1500       |
| `currency`     | String  | USD        |
| `travel_month` | String  | December   |

## Contoh Output

```
========================
KelanaAI
========================
Destination  : Japan
Country      : Japan
Days         : 5
Budget       : 1,500 USD
Currency     : USD
Travel Month : December
========================
```

## Versi

- `v0.1.0` — rilis awal aplikasi konsol KelanaAI.
