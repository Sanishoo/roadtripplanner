# === Stage 23: Прогноз сроков ===
# Project: RoadTripPlanner
from __future__ import annotations


class Stop:
    """Остановка на маршруте с историей посещений."""

    def __init__(self, name: str, city: str, distance: float, overnight: bool) -> None:
        self.name = name
        self.city = city
        self.distance = distance
        self.overnight = overnight
        self.last_visits: list[float] = []

    def add_visit(self, days_ago: float) -> None:
        self.last_visits.append(days_ago)

    def recent_intervals(self, count: int) -> list[float]:
        return self.last_visits[-count:] if count else self.last_visits

    def forecast_next(self, count: int, window: int) -> list[float]:
        """Прогноз ближайших сроков на основе предыдущих интервалов."""
        intervals = self.recent_intervals(window)
        if not intervals:
            return [0.0] * count
        if len(intervals) < 2:
            return [intervals[-1]] * count if intervals else [0.0] * count
        diffs = [intervals[i + 1] - intervals[i] for i in range(len(intervals) - 1)]
        base = sum(diffs) / len(diffs)
        return [base + intervals[-1] + i * base for i in range(count)]
