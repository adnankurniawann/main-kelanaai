"""KelanaAI - aplikasi konsol sederhana untuk merangkum rencana perjalanan."""

LINE = "=" * 24
LABEL_WIDTH = 12


def ask_text(prompt):
    """Minta input teks yang tidak boleh kosong."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input tidak boleh kosong, coba lagi.")


def ask_int(prompt):
    """Minta input angka bulat, ulangi selama input belum valid."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Masukkan angka bulat, contoh: 5")


def ask_float(prompt):
    """Minta input angka desimal, ulangi selama input belum valid."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Masukkan angka, contoh: 1500 atau 1500.50")


def format_budget(budget):
    """Tampilkan budget tanpa desimal jika nilainya bulat."""
    if budget.is_integer():
        return f"{budget:,.0f}"
    return f"{budget:,.2f}"


def print_trip_summary(destination, country, days, budget, currency, travel_month):
    """Cetak ringkasan rencana perjalanan dalam format tabel sederhana."""
    print()
    print(LINE)
    print("KelanaAI")
    print(LINE)
    print(f"{'Destination':<{LABEL_WIDTH}} : {destination}")
    print(f"{'Country':<{LABEL_WIDTH}} : {country}")
    print(f"{'Days':<{LABEL_WIDTH}} : {days}")
    print(f"{'Budget':<{LABEL_WIDTH}} : {format_budget(budget)} {currency}")
    print(f"{'Currency':<{LABEL_WIDTH}} : {currency}")
    print(f"{'Travel Month':<{LABEL_WIDTH}} : {travel_month}")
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
