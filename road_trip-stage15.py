# === Stage 15: Статусы записей ===
# Project: RoadTripPlanner
STOP_STATUS = (
    "draft",
    "planned",
    "active",
    "checked_in",
    "completed",
    "cancelled",
)

STOP_TRANSITIONS = {
    "draft": ("planned", "cancelled"),
    "planned": ("active", "cancelled"),
    "active": ("checked_in", "cancelled"),
    "checked_in": ("completed", "cancelled"),
    "completed": (),
    "cancelled": ("draft",),
}


def can_transition(current, target):
    return target in STOP_TRANSITIONS.get(current, ())


def set_status(stop, status):
    if status not in STOP_STATUS:
        raise ValueError(f"Недопустимый статус: {status!r}")
    if not can_transition(stop.status, status):
        raise ValueError(
            f"Переход из {stop.status!r} в {status!r} запрещён"
        )
    stop.status = status
