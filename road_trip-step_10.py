# === Stage 10: Теги ===
# Project: RoadTripPlanner
from dataclasses import dataclass, field
from typing import Dict, List, Optional

STOP_TAG_LIMIT = 5


@dataclass
class Stop:
    name: str
    city: str
    distance: float
    overnight: bool
    tags: List[str] = field(default_factory=list)

    def add_tag(self, tag: str) -> None:
        tag = tag.strip()
        if not tag:
            return
        if tag not in self.tags:
            self.tags.append(tag)
        if len(self.tags) > STOP_TAG_LIMIT:
            self.tags.pop(0)

    def remove_tag(self, tag: str) -> bool:
        if tag in self.tags:
            self.tags.remove(tag)
            return True
        return False

    def has_tag(self, tag: str) -> bool:
        return tag in self.tags


class StopTagStore:
    def __init__(self, stops: List[Stop]):
        self.stops = list(stops)
        self._by_tag: Dict[str, List[Stop]] = {}

    def _reindex(self) -> None:
        self._by_tag = {}
        for stop in self.stops:
            for tag in stop.tags:
                self._by_tag.setdefault(tag, []).append(stop)

    def add_tag(self, stop: Stop, tag: str) -> None:
        stop.add_tag(tag)
        self._reindex()

    def remove_tag(self, stop: Stop, tag: str) -> bool:
        removed = stop.remove_tag(tag)
        if removed:
            self._reindex()
        return removed

    def find_by_tag(self, tag: str) -> List[Stop]:
        return list(self._by_tag.get(tag, []))

    def find_by_tag_containing(self, tag: str) -> List[Stop]:
        return list(self._by_tag.get(tag, []))

    def find_by_city(self, city: str) -> List[Stop]:
        return [stop for stop in self.stops if stop.city.lower() == city.lower()]

    def find_by_city_startswith(self, prefix: str) -> List[Stop]:
        prefix = prefix.lower()
        return [stop for stop in self.stops if stop.city.lower().startswith(prefix)]

    def list_tags(self) -> List[str]:
        return sorted(self._by_tag.keys())
