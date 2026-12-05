# === Stage 12: Быстрые фильтры ===
# Project: RoadTripPlanner
from datetime import datetime, date


def _parse_today():
    try:
        return datetime.now().date()
    except Exception:
        return date.today()


def is_today(stop):
    if not stop or not stop.get("date"):
        return False
    return stop["date"][:10] == _parse_today().isoformat()


def is_this_week(stop):
    if not stop or not stop.get("date"):
        return False
    record_date = datetime.strptime(stop["date"][:10], "%Y-%m-%d").date()
    today = _parse_today()
    return 0 <= (record_date - today).days <= 6


def is_overdue(stop):
    if not stop or not stop.get("date"):
        return False
    record_date = datetime.strptime(stop["date"][:10], "%Y-%m-%d").date()
    today = _parse_today()
    return record_date < today


def filter_stops(stops, mode):
    if mode == "today":
        return [s for s in stops if is_today(s)]
    if mode == "this_week":
        return [s for s in stops if is_this_week(s)]
    if mode == "overdue":
        return [s for s in stops if is_overdue(s)]
    return []


if __name__ == "__main__":
    sample = [
        {"name": "Заправка", "city": "Саратов", "distance": 120, "date": "2026-01-06"},
        {"name": "Отель", "city": "Уфа", "distance": 300, "date": "2026-01-09"},
        {"name": "Автобус", "city": "Оренбург", "distance": 80, "date": "2026-01-03"},
    ]
    for mode in ("today", "this_week", "overdue"):
        print(mode, "->", filter_stops(sample, mode))
