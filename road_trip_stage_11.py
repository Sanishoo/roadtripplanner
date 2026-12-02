# === Stage 11: Постраничный вывод ===
# Project: RoadTripPlanner
from typing import Any, Dict, List, Optional


class Pagination:
    def __init__(self, page: int = 1, size: int = 10) -> None:
        self.page = page
        self.size = size

    @classmethod
    def from_params(cls, params: Dict[str, Any]) -> "Pagination":
        page = int(params.get("page", 1))
        size = int(params.get("size", 10))
        return cls(page, size)

    def validate(self) -> None:
        if self.page < 1:
            self.page = 1
        if self.size < 1:
            self.size = 1

    def total_pages(self, total_items: int) -> int:
        if self.size <= 0 or total_items <= 0:
            return 0
        return (total_items + self.size - 1) // self.size

    def has_next(self, total_items: int) -> bool:
        return self.page < self.total_pages(total_items)

    def has_prev(self) -> bool:
        return self.page > 1

    def offset(self, total_items: int) -> int:
        start = max((self.page - 1) * self.size, 0)
        end = min(start + self.size, total_items)
        return start, end

    def to_dict(self, total_items: int) -> Dict[str, Any]:
        start, end = self.offset(total_items)
        return {
            "page": self.page,
            "size": self.size,
            "total_items": total_items,
            "total_pages": self.total_pages(total_items),
            "offset": start,
            "limit": end - start,
            "has_next": self.has_next(total_items),
            "has_prev": self.has_prev(),
        }


def paginate(items: List[Any], page: int = 1, size: int = 10) -> Dict[str, Any]:
    pagination = Pagination(page, size)
    pagination.validate()
    total_items = len(items)
    start, end = pagination.offset(total_items)
    return {
        "items": items[start:end],
        "meta": pagination.to_dict(total_items),
    }


def parse_pagination(params: Dict[str, Any]) -> Pagination:
    pagination = Pagination.from_params(params)
    pagination.validate()
    return pagination
