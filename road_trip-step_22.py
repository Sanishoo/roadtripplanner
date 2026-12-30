# === Stage 22: Топ записей ===
# Project: RoadTripPlanner
from typing import List, Callable, Any, TypeVar

T = TypeVar("T")


def top_n(records: List[T], key: Callable[[T], Any], n: int = 1) -> List[T]:
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    if n == 0:
        return []
    return sorted(records, key=key, reverse=True)[:n]


def top_n_desc(records: List[T], key: Callable[[T], Any], n: int = 1) -> List[T]:
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    if n == 0:
        return []
    return sorted(records, key=key)[:n]


class Stop:
    def __init__(self, name: str, city: str, distance: float, overnight: bool):
        self.name = name
        self.city = city
        self.distance = distance
        self.overnight = overnight

    def __repr__(self):
        return f"Stop(name={self.name!r}, city={self.city!r}, distance={self.distance}, overnight={self.overnight})"


if __name__ == "__main__":
    stops = [
        Stop("A", "Город 1", 120.0, True),
        Stop("B", "Город 2", 300.0, False),
        Stop("C", "Город 3", 50.0, True),
        Stop("D", "Город 4", 900.0, False),
    ]

    print("Топ-2 по расстоянию:")
    for s in top_n(stops, lambda s: s.distance, 2):
        print(" ", s)

    print("Топ-3 по расстоянию (по возрастанию):")
    for s in top_n_desc(stops, lambda s: s.distance, 3):
        print(" ", s)

    print("Топ-1 по ночёвке:")
    for s in top_n(stops, lambda s: s.overnight, 1):
        print(" ", s)
