def parse_event(line):
	parts = line.strip().split(maxsplit=2)
	if len(parts) != 3 or parts[1] not in ("DEBUG", "INFO", "WARNING", "ERROR"):
		raise ValueError("invalid event")
	return {"time": parts[0], "level": parts[1], "message": parts[2]}


def count_levels(lines):
	counts = {}
	for line in lines:
		if not line.strip():
			continue
		try:
			level = parse_event(line)["level"]
		except ValueError:
			level = "BROKEN"
		counts[level] = counts.get(level, 0) + 1
	return counts


def top_errors(lines, n):
	errors = {}
	for line in lines:
		if not line.strip():
			continue
		try:
			event = parse_event(line)
		except ValueError:
			continue
		if event["level"] == "ERROR":
			message = event["message"]
			errors[message] = errors.get(message, 0) + 1
	return sorted(errors.items(), key=lambda item: (-item[1], item[0]))[:n]


def format_report(counts, errors):
	result = ["Отчёт по журналу", ""]
	for level in sorted(counts):
		result.append(f"{level}: {counts[level]}")
	result.extend(["", "Частые ошибки:"])
	for message, count in errors:
		result.append(f"- {message} — {count}")
	return "\n".join(result) + "\n"

