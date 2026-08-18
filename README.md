# KelanaAI

Aplikasi konsol untuk merangkum rencana perjalanan: pengguna memasukkan tujuan, lama
perjalanan, dan anggaran, lalu program menampilkan ringkasan lengkap dengan kategori
perjalanan, kategori musim, anggaran harian, serta rekomendasi tempat dan transportasi.

## Struktur Proyek

```
main-kelanaai/
├── README.md
├── requirements.txt
├── backend/
│   ├── main.py                  # presentation layer (REST API + konsol)
│   └── services/
│       └── trip_service.py      # logika bisnis
└── frontend/
    └── .gitkeep
```

Pemisahan tanggung jawab: `main.py` hanya mengurus interaksi pengguna, sementara semua
aturan bisnis berada di `services/trip_service.py` sehingga bisa dipakai ulang dan diuji
secara terpisah.

## Menjalankan

Butuh Python 3.8+. Pasang dependensi terlebih dahulu:

```bash
pip install -r requirements.txt
```

### Aplikasi konsol

```bash
python backend/main.py
```

### REST API

Dijalankan dari dalam folder `backend/`:

```bash
uvicorn main:app --reload
```

Swagger UI tersedia di http://localhost:8000/docs.

| Method | Endpoint                    | Contoh Response                             |
| ------ | --------------------------- | ------------------------------------------- |
| GET    | `/api/v1/recommendations`   | `["Tokyo Tower", "Mount Fuji", "Shibuya"]`  |
| GET    | `/api/v1/transportations`   | `["Bus", "Train", "Flight"]`                |

## Input

| Variabel       | Tipe    | Contoh   |
| -------------- | ------- | -------- |
| `destination`  | String  | Japan    |
| `country`      | String  | Japan    |
| `days`         | Integer | 5        |
| `budget`       | Float   | 1500     |
| `currency`     | String  | USD      |
| `travel_month` | String  | December |

## Logika Bisnis (`services/trip_service.py`)

| Fungsi                   | Aturan                                                        |
| ------------------------ | ------------------------------------------------------------- |
| `get_trip_category`      | `< 1000` Backpacker · `1000–3000` Standard · `> 3000` Luxury  |
| `get_travel_season`      | December → Peak Season · June → Holiday Season · lainnya → Regular Season |
| `calculate_daily_budget` | `budget / days`                                               |
| `get_recommended_places` | list tempat rekomendasi, ditampilkan lewat loop `for`         |
| `get_transportations`    | list pilihan moda transportasi                                |

## Contoh Output

```
==================================
KelanaAI
==================================
Destination   : Japan
Country       : Japan
Days          : 5
Budget        : 1,500 USD
Category      : Standard
Daily Budget  : 300 USD/Day
Travel Month  : December
Season        : Peak Season

Recommended Places
- Tokyo Tower
- Mount Fuji
- Shibuya

Transportation Options
- Bus
- Train
- Flight
==================================
```

## Versi

- `v0.1.0` — rilis awal aplikasi konsol KelanaAI.
- `session-2` — modularisasi logika bisnis ke `services/trip_service.py` dan penambahan
  kategori perjalanan, season, anggaran harian, serta rekomendasi tempat.
- Endpoint REST `/api/v1/recommendations` dan `/api/v1/transportations` menggunakan FastAPI.
