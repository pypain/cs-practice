def parse_record(line: str) -> dict:
    city, temperature, date = (field.strip() for field in line.split(";"))
    return {"city": city, "temp": float(temperature), "date": date}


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
