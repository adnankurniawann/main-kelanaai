"""Logika bisnis KelanaAI: kategori perjalanan, season, budget, dan rekomendasi."""

RECOMMENDED_PLACES = ["Tokyo Tower", "Mount Fuji", "Shibuya"]
TRANSPORTATIONS = ["Bus", "Train", "Flight"]


def get_trip_category(budget):
    """Kategori perjalanan berdasarkan total anggaran."""
    if budget < 1000:
        return "Backpacker"
    if budget <= 3000:
        return "Standard"
    return "Luxury"


def get_travel_season(month):
    """Kategori musim berdasarkan bulan keberangkatan."""
    normalized = month.strip().lower()
    if normalized == "december":
        return "Peak Season"
    if normalized == "june":
        return "Holiday Season"
    return "Regular Season"


def calculate_daily_budget(budget, days):
    """Anggaran per hari. Mengembalikan 0.0 jika days tidak masuk akal."""
    if days <= 0:
        return 0.0
    return budget / days


def get_recommended_places():
    """Daftar tempat yang direkomendasikan."""
    return list(RECOMMENDED_PLACES)


def get_transportations():
    """Daftar pilihan moda transportasi."""
    return list(TRANSPORTATIONS)
