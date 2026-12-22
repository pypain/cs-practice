import json


def csv_to_records(text):
	lines = text.splitlines()
	if not lines:
		return []
	header = lines[0].split(",")
	return [dict(zip(header, line.split(","))) for line in lines[1:] if line.strip()]

def parse_value(value):
	value = value.strip()
	if value.lower() in ("true", "yes"):
		return True
	if value.lower() in ("false", "no"):
		return False
	try:
		return int(value)
	except ValueError:
		try:
			return float(value)
		except ValueError:
			return value


def parse_settings(lines):
	settings = {}
	current = None
	for line in lines:
		line = line.split("#", 1)[0].strip()
		if not line:
			continue
		if line.startswith("- ") and current is not None:
			settings[current].append(parse_value(line[2:]))
		else:
			key, value = line.split(":", 1)
			key = key.strip()
			value = value.strip()
			if value:
				settings[key] = parse_value(value)
				current = None
			else:
				settings[key] = []
				current = key
	return settings


def merge_by_key(rows, extra, key):
	result = []
	for row in rows:
		merged = dict(extra.get(row.get(key), {}))
		merged.update(row)
		result.append(merged)
	return result


def records_to_json(records):
	return json.dumps(records, sort_keys=True, indent=2, ensure_ascii=False)