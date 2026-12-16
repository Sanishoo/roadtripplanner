# === Stage 16: Смена статуса ===
# Project: RoadTripPlanner
from enum import Enum


class StopStatus(Enum):
    PLANNED = "planned"
    REACHED = "reached"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"


_TRANSITION_TABLE = {
    (StopStatus.PLANNED, StopStatus.REACHED): "реализован план доjazdu",
    (StopStatus.PLANNED, StopStatus.SKIPPED): "остановка не нужна",
    (StopStatus.REACHED, StopStatus.SKIPPED): "остановка не нужна",
    (StopStatus.REACHED, StopStatus.CANCELLED): "маршрут изменён",
    (StopStatus.SKIPPED, StopStatus.CANCELLED): "маршрут изменён",
    (StopStatus.PLANNED, StopStatus.CANCELLED): "маршрут изменён",
}


class Stop:
    def __init__(self, name, city, distance):
        self.name = name
        self.city = city
        self.distance = distance
        self.status = StopStatus.PLANNED

    def set_status(self, new_status, reason=None):
        if new_status not in StopStatus:
            raise ValueError("неизвестный статус")
        allowed = _TRANSITION_TABLE.get((self.status, new_status))
        if allowed is None:
            raise ValueError(
                f"нельзя перейти из {self.status.value} в {new_status.value}"
            )
        self.status = new_status
        self.last_reason = reason


def test_transitions():
    stop = Stop("АЗС", "Москва", 12.5)
    stop.set_status(StopStatus.REACHED, "приехали за топливом")
    assert stop.status is StopStatus.REACHED and stop.last_reason == "приехали за топливом"
    stop.set_status(StopStatus.SKIPPED, "АЗС не нужна")
    assert stop.status is StopStatus.SKIPPED
    try:
        stop.set_status(StopStatus.CANCELLED)
    except ValueError:
        pass
    else:
        raise AssertionError("ожидалось исключение")
