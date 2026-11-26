# === Stage 8: Текстовый поиск ===
# Project: RoadTripPlanner
def highlight_stop(text, needle, *, case_insensitive=True):
    if not needle:
        return text
    if case_insensitive:
        text = text.casefold()
        needle = needle.casefold()
    start = text.find(needle)
    if start == -1:
        return text
    end = start + len(needle)
    return text[:start] + '*' + text[start:end] + '*' + text[end:]


def find_stops(stops, needle, *, case_insensitive=True):
    results = []
    for stop in stops:
        fields = []
        if stop.name:
            fields.append(stop.name)
        if stop.city:
            fields.append(stop.city)
        if stop.night:
            fields.append(str(stop.night))
        if stop.distance:
            fields.append(str(stop.distance))
        match = any(highlight_stop(field, needle, case_insensitive=case_insensitive) != field for field in fields)
        if match:
            results.append(stop)
    return results


class Stop:
    def __init__(self, name, city, distance, night):
        self.name = name
        self.city = city
        self.distance = distance
        self.night = night


class Leg:
    def __init__(self, name, distance, night):
        self.name = name
        self.distance = distance
        self.night = night


if __name__ == "__main__":
    stops = [
        Stop("Moscow", "Moscow", 0, "No"),
        Stop("Ryazan", "Ryazan", 197, "Yes"),
        Stop("Kursk", "Kursk", 506, "Yes"),
    ]
    needle = "ryaz"
    results = find_stops(stops, needle)
    for stop in results:
        print(f"{stop.name} ({stop.city})")
    print()
    print("Highlighted:")
    for stop in results:
        print(f"{stop.name} ({stop.city})")
