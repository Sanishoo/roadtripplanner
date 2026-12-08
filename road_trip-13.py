# === Stage 13: Массовое обновление ===
# Project: RoadTripPlanner
from typing import Callable, Iterable, List, Optional

Stop = dict


def preview_changes(
    stops: Iterable[Stop],
    predicate: Callable[[Stop], bool],
    mutator: Callable[[Stop], None],
) -> List[Stop]:
    """Показать, какие остановки затронет обновление, прежде чем применить его."""
    affected: List[Stop] = []
    for stop in stops:
        if predicate(stop):
            affected.append(stop)
    return affected


def apply_batch_update(
    stops: List[Stop],
    predicate: Callable[[Stop], bool],
    mutator: Callable[[Stop], None],
) -> int:
    """Применить mutator ко всем остановкам, удовлетворяющим predicate.

    Возвращает количество изменённых записей.
    """
    count = 0
    for stop in stops:
        if predicate(stop):
            mutator(stop)
            count += 1
    return count


def set_distance(
    stop: Stop,
    distance: float,
) -> None:
    stop["distance"] = distance


def set_has_accommodation(
    stop: Stop,
    has_accommodation: bool,
) -> None:
    stop["accommodation"] = has_accommodation


def update_stops_where(
    stops: List[Stop],
    predicate: Callable[[Stop], bool],
    mutator: Callable[[Stop], None],
) -> int:
    """Удобная обёртка: сначала предпросмотр, затем применение.

    Возвращает число применённых изменений.
    """
    affected = preview_changes(stops, predicate, mutator)
    return apply_batch_update(stops, predicate, mutator)


def main() -> None:
    stops: List[Stop] = [
        {"name": "Смоленск", "city": "Смоленск", "distance": 120, "accommodation": True},
        {"name": "Вязьма", "city": "Вязьма", "distance": 60, "accommodation": False},
        {"name": "Москва", "city": "Москва", "distance": 250, "accommodation": True},
    ]

    predicate = lambda stop: stop["city"] == "Вязьма"
    mutator = set_distance

    affected = preview_changes(stops, predicate, mutator)
    print("Затронутые остановки:", [s["name"] for s in affected])
    print("Изменений:", update_stops_where(stops, predicate, mutator))
    print("Итог:", stops)


if __name__ == "__main__":
    main()
