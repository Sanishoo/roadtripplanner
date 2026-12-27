# === Stage 21: Аномальные значения ===
# Project: RoadTripPlanner
import statistics


def find_outliers(values, z_threshold=3.0):
    """
    Выявляет аномальные значения числового поля «остановка»
    простым статистическим методом: по отклонению от среднего.
    Возвращает список пар (индекс, значение) для аномальных точек.
    """
    if len(values) < 2:
        return []

    mean = statistics.mean(values)
    std_dev = statistics.pstdev(values)
    if std_dev == 0:
        return []

    outliers = []
    for index, value in enumerate(values):
        if abs(value - mean) > z_threshold * std_dev:
            outliers.append((index, value))
    return outliers


def mark_outlier_stops(stops, z_threshold=3.0):
    """
    Помечает аномальные остановки в списке объектов,
    добавляя флаг is_anomaly для каждого элемента.
    """
    distances = [stop.distance for stop in stops]
    outlier_indices = {index for index, _ in find_outliers(distances, z_threshold)}
    for stop in stops:
        stop.is_anomaly = stop.distance in outlier_indices
    return stops
