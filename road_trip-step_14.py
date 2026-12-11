# === Stage 14: Избранное ===
# Project: RoadTripPlanner
from dataclasses import dataclass, field
from typing import List, Set


@dataclass
class Stop:
    """Остановка с возможностью добавления в избранное."""

    name: str
    city: str
    distance: float
    overnight: bool

    is_favorite: bool = False

    def toggle_favorite(self) -> None:
        """Переключает пометку избранного."""
        self.is_favorite = not self.is_favorite

    def mark_favorite(self) -> None:
        """Ставит пометку избранного."""
        self.is_favorite = True

    def unmark_favorite(self) -> None:
        """Снимает пометку избранного."""
        self.is_favorite = False

    def is_in_favorite(self) -> bool:
        """Возвращает True, если остановка в избранном."""
        return self.is_favorite


@dataclass
class FavoriteList:
    """Хранит ссылки на остановки, добавленные в избранное."""

    _stops: Set[Stop] = field(default_factory=set, repr=False)

    def add(self, stop: Stop) -> None:
        """Добавляет остановку в список избранных."""
        if stop in self._stops:
            return
        self._stops.add(stop)

    def remove(self, stop: Stop) -> None:
        """Удаляет остановку из списка избранных."""
        self._stops.discard(stop)

    def contains(self, stop: Stop) -> bool:
        """Проверяет, есть ли остановка в списке избранных."""
        return stop in self._stops

    def favorites(self) -> List[Stop]:
        """Возвращает список избранных остановок."""
        return sorted(self._stops, key=lambda s: s.name)

    def __len__(self) -> int:
        return len(self._stops)


class FavoriteManager:
    """Управляет избранными остановками в маршруте."""

    def __init__(self, stops: List[Stop]) -> None:
        self._list = FavoriteList()
        for stop in stops:
            if stop.is_favorite:
                self._list.add(stop)

    def toggle(self, stop: Stop) -> None:
        """Переключает остановку в избранном."""
        if self._list.contains(stop):
            self._list.remove(stop)
        else:
            self._list.add(stop)

    def add(self, stop: Stop) -> None:
        """Добавляет остановку в избранное."""
        self._list.add(stop)

    def remove(self, stop: Stop) -> None:
        """Удаляет остановку из избранного."""
        self._list.remove(stop)

    def favorites(self) -> List[Stop]:
        """Возвращает список избранных остановок."""
        return self._list.favorites()

    def count(self) -> int:
        """Возвращает количество избранных остановок."""
        return len(self._list)
