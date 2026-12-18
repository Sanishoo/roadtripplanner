# === Stage 17: История изменений ===
# Project: RoadTripPlanner
from datetime import datetime


class StopHistoryEntry:
    def __init__(self, changed_field, old_value, new_value, changed_at):
        self.changed_field = changed_field
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at

    def __str__(self):
        return (
            f"[{self.changed_at}] {self.changed_field}: "
            f"{self.old_value} -> {self.new_value}"
        )


class StopHistory:
    def __init__(self):
        self.entries = []

    def add(self, stop, field, old_value, new_value):
        entry = StopHistoryEntry(
            changed_field=field,
            old_value=old_value,
            new_value=new_value,
            changed_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )
        self.entries.append(entry)

    def get_history(self):
        return list(self.entries)

    def __str__(self):
        if not self.entries:
            return "История изменений пустая"
        return "\n".join(str(entry) for entry in self.entries)


def create_stop_history(stop):
    history = StopHistory()
    history.add(stop, "name", stop.name, stop.name)
    history.add(stop, "city", stop.city, stop.city)
    history.add(stop, "distance", stop.distance, stop.distance)
    history.add(stop, "is_night", stop.is_night, stop.is_night)
    return history


def update_stop_history(history, stop, field, new_value):
    if field == "name":
        old_value = stop.name
        stop.name = new_value
    elif field == "city":
        old_value = stop.city
        stop.city = new_value
    elif field == "distance":
        old_value = stop.distance
        stop.distance = new_value
    elif field == "is_night":
        old_value = stop.is_night
        stop.is_night = new_value
    else:
        raise ValueError(f"Неизвестное поле: {field}")
    history.add(stop, field, old_value, new_value)
    return stop
