def parse_record(line: str) -> dict:
    fields = line.split(";")
    if len(fields) != 3:
        raise ValueError("В записи должно быть ровно три поля")

    city, temperature, date = (field.strip() for field in fields)
    if not city or not date:
        raise ValueError("Город и дата должны быть заполнены")

    try:
        temp = float(temperature)
    except ValueError as error:
        raise ValueError("Температура должна быть числом") from error

    return {"city": city, "temp": temp, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            records.append(parse_record(line))
        except ValueError:
            continue
    return records


def average_by_city(records: list[dict]) -> dict:
    totals = {}
    counts = {}
    for record in records:
        city = record["city"]
        totals[city] = totals.get(city, 0.0) + record["temp"]
        counts[city] = counts.get(city, 0) + 1

    return {city: round(total / counts[city], 1) for city, total in totals.items()}


def warmest_city(records: list[dict]) -> str:
    averages = average_by_city(records)
    return min(averages, key=lambda city: (-averages[city], city), default="")
