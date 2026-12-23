# === Stage 19: Месячный отчёт ===
# Project: RoadTripPlanner
from datetime import datetime


def get_last_month(year, month):
    if month == 1:
        return (year - 1, 12)
    return (year, month - 1)


def format_month(year, month):
    return datetime(year, month, 1).strftime("%B %Y")


def build_month_report(records, reference_records=None):
    if reference_records is None:
        reference_records = []

    current_stops = sum(1 for r in records if r.get("stop"))
    current_distance = sum(float(r.get("distance", 0)) for r in records)
    current_nights = sum(int(r.get("night", 0)) for r in records)
    current_budget = sum(float(r.get("budget", 0)) for r in records)

    reference_stops = sum(1 for r in reference_records if r.get("stop"))
    reference_distance = sum(float(r.get("distance", 0)) for r in reference_records)
    reference_nights = sum(int(r.get("night", 0)) for r in reference_records)
    reference_budget = sum(float(r.get("budget", 0)) for r in reference_records)

    def diff(current, reference):
        delta = current - reference
        if reference == 0:
            return (float("inf") if delta > 0 else float("-inf"))
        return delta / reference


    report = {
        "month": format_month(*get_last_month(datetime.now().year, datetime.now().month)),
        "current": {
            "stops": current_stops,
            "distance_km": current_distance,
            "nights": current_nights,
            "budget": current_budget,
        },
        "reference": {
            "stops": reference_stops,
            "distance_km": reference_distance,
            "nights": reference_nights,
            "budget": reference_budget,
        },
        "comparison": {
            "stops": diff(current_stops, reference_stops),
            "distance_km": diff(current_distance, reference_distance),
            "nights": diff(current_nights, reference_nights),
            "budget": diff(current_budget, reference_budget),
        },
    }
    return report
