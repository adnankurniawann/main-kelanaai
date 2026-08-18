"""KelanaAI - presentation layer: REST API (FastAPI) dan aplikasi konsol."""

from fastapi import FastAPI

from services.trip_service import (
    calculate_daily_budget,
    get_recommended_places,
    get_transportations,
    get_travel_season,
    get_trip_category,
)

app = FastAPI(
    title="KelanaAI API",
    description="API rencana perjalanan KelanaAI.",
    version="0.2.0",
)


@app.get("/api/v1/recommendations", tags=["trip"])
def read_recommendations():
    """Daftar rekomendasi tempat wisata."""
    return get_recommended_places()


@app.get("/api/v1/transportations", tags=["trip"])
def read_transportations():
    """Daftar pilihan moda transportasi."""
    return get_transportations()


LINE = "=" * 34
LABEL_WIDTH = 13


def ask_text(prompt):
    """Minta input teks yang tidak boleh kosong."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input tidak boleh kosong, coba lagi.")


def ask_int(prompt):
    """Minta input angka bulat positif, ulangi selama input belum valid."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("Masukkan angka bulat, contoh: 5")
            continue
        if value <= 0:
            print("Jumlah hari harus lebih dari 0.")
            continue
        return value


def ask_float(prompt):
    """Minta input angka desimal, ulangi selama input belum valid."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Masukkan angka, contoh: 1500 atau 1500.50")


def format_number(value):
    """Tampilkan angka tanpa desimal jika nilainya bulat."""
    if float(value).is_integer():
        return f"{value:,.0f}"
    return f"{value:,.2f}"


def print_trip_summary(destination, country, days, budget, currency, travel_month):
    """Cetak ringkasan perjalanan lengkap dengan kategori, season, dan rekomendasi."""
    category = get_trip_category(budget)
    season = get_travel_season(travel_month)
    daily_budget = calculate_daily_budget(budget, days)

    print()
    print(LINE)
    print("KelanaAI")
    print(LINE)
    print(f"{'Destination':<{LABEL_WIDTH}} : {destination}")
    print(f"{'Country':<{LABEL_WIDTH}} : {country}")
    print(f"{'Days':<{LABEL_WIDTH}} : {days}")
    print(f"{'Budget':<{LABEL_WIDTH}} : {format_number(budget)} {currency}")
    print(f"{'Category':<{LABEL_WIDTH}} : {category}")
    print(f"{'Daily Budget':<{LABEL_WIDTH}} : {format_number(daily_budget)} {currency}/Day")
    print(f"{'Travel Month':<{LABEL_WIDTH}} : {travel_month}")
    print(f"{'Season':<{LABEL_WIDTH}} : {season}")
    print()
    print("Recommended Places")
    for place in get_recommended_places():
        print(f"- {place}")
    print()
    print("Transportation Options")
    for transportation in get_transportations():
        print(f"- {transportation}")
    print(LINE)


def main():
    print(LINE)
    print("KelanaAI - Rencana Perjalanan")
    print(LINE)

    destination = ask_text("Destination  : ")
    country = ask_text("Country      : ")
    days = ask_int("Days         : ")
    budget = ask_float("Budget       : ")
    currency = ask_text("Currency     : ")
    travel_month = ask_text("Travel Month : ")

    print_trip_summary(destination, country, days, budget, currency, travel_month)


if __name__ == "__main__":
    main()
