from load_data import ROOT, load_data


def mean(values):
    return sum(values) / len(values)


def group_means(rows, key):
    groups = {}
    for row in rows:
        group = row[key]
        groups.setdefault(group, []).append(row["lifeExp"])
    return {group: mean(values) for group, values in groups.items()}


def in_year(rows, year):
    return [row for row in rows if row["year"] == year]


def summarize(rows):
    by_year = group_means(rows, "year")
    last_year = max(by_year)
    latest = in_year(rows, last_year)
    continents = group_means(latest, "continent")
    leader = max(continents, key=continents.get)
    lines = [
        f"Строк в CSV: {len(rows)}",
        f"Стран: {len(set(r['country'] for r in rows))}",
        "Средняя ожидаемая продолжительность жизни, лет (равный вес стран):",
    ]
    for year in sorted(by_year):
        lines.append(f"{year}: {by_year[year]:.2f}")
    lines.append(f"По континентам за {last_year} год:")
    for name in sorted(continents):
        size = sum(r["continent"] == name for r in latest)
        lines.append(f"{name}: {continents[name]:.2f} (стран: {size})")
    lines.append(f"Лидер: {leader}, {continents[leader]:.2f} года")
    return lines
