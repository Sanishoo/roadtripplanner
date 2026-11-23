# === Stage 7: Сортировка записей ===
# Project: RoadTripPlanner
def sort_stops(stops, key_field="название", order="asc"):
    """Сортирует список записей 'остановка' по указанному полю.

    key_field: название поля для сортировки ('название' или 'date_created')
    order: 'asc' для возрастания, 'desc' для убывания

    Работает как с обычным списком dicts, так и с объектами,
    имеющими соответствующие атрибуты.
    """
    def get_value(record):
        if isinstance(record, dict):
            return record.get(key_field)
        return getattr(record, key_field, None)

    def sort_key(record):
        value = get_value(record)
        if value is None:
            return (1, 0)
        return (0, _date_sort_key(value))

    def compare(a, b):
        ka, kb = sort_key(a), sort_key(b)
        if ka != kb:
            return -1 if ka < kb else 1
        return 0

    return sorted(stops, key=functools.cmp_to_key(compare), reverse=(order == "desc"))


def _date_sort_key(value):
    """Возвращает кортеж для корректной сортировки даты и строки."""
    if isinstance(value, (int, float)):
        return (0, value)
    if isinstance(value, str):
        try:
            from datetime import datetime
            return (0, datetime.fromisoformat(value).timestamp())
        except (ValueError, TypeError):
            return (1, value)
    return (2, str(value))


import functools
