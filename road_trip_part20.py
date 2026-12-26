# === Stage 20: Скользящее среднее ===
# Project: RoadTripPlanner
from typing import List, Iterable


def moving_average(values: Iterable[float], window: int = 3) -> List[float]:
    """Скользящее среднее по числовому показателю остановки с фиксированным окном."""
    values = list(values)
    if window < 1:
        raise ValueError("окно должно быть не менее 1")
    if not values:
        return []
    result: List[float] = []
    window = min(window, len(values))
    running = sum(values[:window])
    result.append(running / window)
    for i in range(window, len(values)):
        running += values[i] - values[i - window]
        result.append(running / window)
    return result


def moving_average_by_stop(stops: List[dict],
                           key: str,
                           window: int = 3) -> List[float]:
    """Скользящее среднее по числовому показателю из списка остановок."""
    series = [float(stop[key]) for stop in stops if key in stop and stop[key] is not None]
    return moving_average(series, window)


if __name__ == "__main__":
    stops = [
        {"name": "Минск", "distance": 0, "cost": 120.0},
        {"name": "Брест", "distance": 250, "cost": 150.0},
        {"name": "Гомель", "distance": 400, "cost": 130.0},
        {"name": "Могилёв", "distance": 520, "cost": 140.0},
        {"name": "Витебск", "distance": 650, "cost": 160.0},
        {"name": "Смоленск", "distance": 800, "cost": 180.0},
    ]
    print("расстояния:", moving_average_by_stop(stops, "distance"))
    print("стоимости:", moving_average_by_stop(stops, "cost"))
