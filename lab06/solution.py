def count_by_extension(paths):
    counts = {}
    for path in paths:
        name = path.rsplit("/", 1)[-1]
        if "." in name and not (name.startswith(".") and name.count(".") == 1):
            extension = name.rsplit(".", 1)[-1].lower()
        else:
            extension = ""
        counts[extension] = counts.get(extension, 0) + 1
    return counts


def deepest_path(paths):
    if not paths:
        return ""
    return min(paths, key=lambda path: (-path.count("/"), path))


def human_size(n_bytes):
    units = ("Б", "КБ", "МБ", "ГБ", "ТБ")
    size = n_bytes
    for unit in units:
        if size < 1024 or unit == "ТБ":
            if unit == "Б":
                return f"{size} Б"
            return f"{size:.1f} {unit}"
        size /= 1024