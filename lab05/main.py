from pathlib import Path
from logstats import count_levels, top_errors, format_report


def main():
	path = input().strip()
	with open(path, encoding="utf-8") as log:
		counts = count_levels(log)
	with open(path, encoding="utf-8") as log:
		errors = top_errors(log, 3)
	print(sum(counts.values()))
	print(counts.get("ERROR", 0))
	print(counts.get("BROKEN", 0))
	with open(Path(__file__).with_name("report.txt"), "w", encoding="utf-8") as report:
		report.write(format_report(counts, errors))


if __name__ == "__main__":
	main()
