import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

from load_data import ROOT, load_data
from analysis import group_means, in_year

FOLDER = ROOT / "charts"
BLUE = "#24569b"
TEAL = "#007d72"
LABELS = {"Africa": "Африка", "Americas": "Америка", "Asia": "Азия",
          "Europe": "Европа", "Oceania": "Океания"}


def plot(title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    ax.set_title(title, loc="left", fontsize=15, weight="bold", pad=15)
    ax.set_xlabel(xlabel, labelpad=9)
    ax.set_ylabel(ylabel, labelpad=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dde4ed")
    return fig, ax


def save(fig, name):
    fig.savefig(FOLDER / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def timeline(rows):
    averages = group_means(rows, "year")
    years = sorted(averages)
    values = [averages[y] for y in years]
    fig, ax = plot("Ожидаемая продолжительность жизни в 142 странах",
                   "Год", "Среднее по странам, лет")
    ax.plot(years, values, color=BLUE, marker="o", linewidth=2.5)
    ax.set_xticks(years)
    ax.margins(y=0.15)
    for year, value in zip(years, values):
        ax.annotate(f"{value:.1f}", (year, value), xytext=(0, 10),
                    textcoords="offset points", ha="center")
    save(fig, "01_years.png")


def by_continent(latest, year):
    averages = group_means(latest, "continent")
    names = sorted(averages, key=averages.get, reverse=True)
    fig, ax = plot(f"Продолжительность жизни по континентам в {year} году",
                   "Континент", "Среднее по странам, лет")
    bars = ax.bar([LABELS[k] for k in names], [averages[k] for k in names],
                  color=TEAL, width=0.62)
    ax.set_ylim(0, 95)
    ax.bar_label(bars, fmt="%.2f", padding=5)
    save(fig, "02_continents.png")
