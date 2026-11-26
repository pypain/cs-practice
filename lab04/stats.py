def parse_record(line: str) -> dict:
    city, temperature, date = (field.strip() for field in line.split(";"))
    return {"city": city, "temp": float(temperature), "date": date}
