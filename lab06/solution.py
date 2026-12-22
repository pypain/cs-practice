def count_by_extension(paths):
	counts = {}
	for path in paths:
		name = path.rsplit("/", 1)[-1]
		extension = name.rsplit(".", 1)[-1].lower() if "." in name else ""
		counts[extension] = counts.get(extension, 0) + 1
	return counts


def deepest_path(paths):
	if not paths:
		return ""
	return min(paths, key=lambda path: (-path.count("/"), path))


def human_size(n_bytes):
	units = ("B", "KB", "MB", "GB", "TB")
	size = n_bytes
	for unit in units:
		if size < 1024 or unit == "TB":
			if unit == "B":
				return f"{size} B"
			return f"{size:.1f} {unit}"
		size /= 1024