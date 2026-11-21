# === Stage 9: Постраничный вывод ===
# Project: RadioLogbook
page = 1
size = 20


def parse_range(value):
    if not value:
        return None
    value = value.strip().lower()
    for token in value.replace(" ", "").replace("-", "/").split("/"):
        if "/" in token:
            start, end = token.split("/")
            try:
                return int(start), int(end)
            except ValueError:
                return None
        else:
            try:
                return int(token), int(token)
            except ValueError:
                return None


def normalize_range(value):
    parsed = parse_range(value)
    if parsed is None:
        return None
    if parsed[1] < parsed[0]:
        parsed = (parsed[1], parsed[0])
    return parsed


def page_items(items, page, size):
    start = (page - 1) * size
    return items[start:start + size]


def total_pages(items, size):
    if size <= 0:
        return 0
    return (len(items) + size - 1) // size


def render_page(items, page, size, fields=("date", "range", "callsign", "report")):
    lines = []
    for item in page_items(items, page, size):
        parts = []
        for field in fields:
            parts.append(str(getattr(item, field, "")))
        lines.append(" | ".join(parts))
    return "\n".join(lines)


def build_page_controls(items, page, size, max_size=100):
    total = len(items)
    pages = total_pages(items, size)
    controls = []
    controls.append(f"Страница {page} из {pages}")
    controls.append(f"Показано {min(size, total - (page - 1) * size)} из {total}")
    if page > 1:
        controls.append(f"Назад: /page?num={page - 1}")
    if page < pages:
        controls.append(f"Вперед: /page?num={page + 1}")
    controls.append(f"Размер: {size}")
    return " ".join(controls)
