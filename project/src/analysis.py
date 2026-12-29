import numpy as np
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

    gap = continents["Europe"] - continents["Africa"]
    lines.append(f"Европа минус Африка: {gap:.2f} года")
    # Население умножаем на ВВП на человека, затем переводим в миллиарды.
    gdp = [row["pop"] * row["gdpPercap"] / 1e9 for row in latest]
    lines.append(f"Средний расчётный ВВП страны в {last_year} г.: {mean(gdp):.2f} млрд долл.")
    return lines



def numpy_results(rows):
    values = np.array([row["lifeExp"] for row in rows])
    above_average = values[values > values.mean()]
    table = np.array([[r["gdpPercap"], r["lifeExp"]] for r in rows])
    lines = [
        "",
        "NumPy. Все наблюдения за весь период",
        f"Форма массива: {values.shape}",
        f"Среднее: {values.mean():.2f} года, максимум: {values.max():.2f} года",
        f"Наблюдений выше среднего: {len(above_average)}",
        f"Таблица [ВВП на человека, продолжительность жизни]: {table.shape}",
        "Первые три строки:",
        str(table[:3, :2].round(2)),
    ]
    lines.append("Корреляция логарифма ВВП на человека и продолжительности жизни:")
    for year in sorted(set(r["year"] for r in rows)):
        countries = in_year(rows, year)
        income = np.array([r["gdpPercap"] for r in countries])
        life = np.array([r["lifeExp"] for r in countries])
        # По логарифмической шкале одинаковый шаг означает одинаковый рост в разах.
        correlation = np.corrcoef(np.log10(income), life)[0, 1]
        lines.append(f"{year}: {correlation:.3f}")
    return lines


def main():
    rows = load_data()
    lines = summarize(rows) + numpy_results(rows)
    text = "\n".join(lines)
    print(text)
    folder = ROOT / "results"
    folder.mkdir(exist_ok=True)
    (folder / "answers.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

