# === Stage 9: Поиск по нескольким словам ===
# Project: RoadTripPlanner
def parse_stop_query(query, stops):
    """Поиск остановки по нескольким обязательным словам с поддержкой исключений.

    В запросе можно использовать несколько слов, которые должны встречаться
    в названии или городе остановки. Перед словом ставится знак минус '-',
    чтобы исключить остановки, содержащие это слово.
    """
    tokens = query.split()
    required = []
    excluded = []
    for token in tokens:
        if token.startswith('-'):
            excluded.append(token[1:].strip().lower())
        else:
            required.append(token.lower())

    results = []
    for stop in stops:
        haystack = (stop.name + ' ' + stop.city).lower()
        if any(word in haystack for word in required):
            if not any(word in haystack for word in excluded):
                results.append(stop)
    return results


def load_stops(filename):
    """Чтение списка остановок из файла в формате CSV.

    Каждая строка файла должна содержать название и город, разделённые
    символом запятой. Возвращает список объектов Stop.
    """
    import csv
    from stop import Stop

    stops = []
    with open(filename, newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) >= 2:
                stops.append(Stop(row[0], row[1]))
    return stops


def find_stops(query, filename):
    """Загрузка остановок из файла и поиск по запросу.

    Принимает строковый запрос с обязательными и исключающими словами,
    а также имя файла с CSV-данными об остановках. Возвращает список
    найденных объектов Stop.
    """
    stops = load_stops(filename)
    return parse_stop_query(query, stops)


if __name__ == '__main__':
    test_data = 'Moscow, Москва\nSaint Petersburg, Спб\nKazan, Казань\nRostov, Ростов'
    with open('stops.csv', 'w', encoding='utf-8') as file:
        file.write(test_data)

    found = find_stops('москва -спб', 'stops.csv')
    for stop in found:
        print(stop.name, stop.city)

    import os
    os.remove('stops.csv')
