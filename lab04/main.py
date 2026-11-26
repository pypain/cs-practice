import sys

from stats import average_by_city, read_valid, warmest_city


def main():
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)
    rejected = sum(bool(line.strip()) for line in lines) - len(records)
    city = warmest_city(records)
    averages = average_by_city(records)

    print(len(records))
    print(rejected)
    print(f"{averages.get(city, 0.0):.1f}")


if __name__ == "__main__":
    main()
