# === Stage 18: Общая сводка ===
# Project: RoadTripPlanner
from collections import Counter
from datetime import datetime


def summarize_stops(stops):
    """Сводка по всем «остановка»: количество, распределение по «город» и самые свежие записи."""
    count = len(stops)
    cities = Counter(stop["город"] for stop in stops if stop.get("город"))
    latest = sorted(
        (stop for stop in stops if stop.get("дата")),
        key=lambda s: s["дата"],
        reverse=True,
    )[:5]
    return count, cities, latest


def print_summary(stops):
    count, cities, latest = summarize_stops(stops)
    print("Всего остановок:", count)
    print("Распределение по городам:")
    for city, number in cities.most_common():
        print(f"  {city}: {number}")
    print("Самые свежие записи:")
    for stop in latest:
        print(f"  {stop['город']} — {stop['дата']}")
