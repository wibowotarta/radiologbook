# === Stage 18: Месячный отчёт ===
# Project: RadioLogbook
import calendar
import datetime
from collections import Counter


def _parse_entry(entry):
    date = None
    band = None
    callsign = None
    if isinstance(entry, str):
        parts = entry.strip().split()
        for token in parts:
            if token.isdigit():
                date = datetime.date.fromisoformat(token)
            elif "/" in token:
                band = token
            else:
                callsign = token
    return date, band, callsign


def monthly_report(entries, reference_date=None):
    if reference_date is None:
        reference_date = datetime.date.today()
    year, month = reference_date.year, reference_date.month

    by_month = Counter()
    by_band = Counter()
    correspondents = set()

    for entry in entries:
        date, band, callsign = _parse_entry(entry)
        if date is None:
            continue
        if date.year != year or date.month != month:
            continue
        by_month[(date.year, date.month)] += 1
        if band:
            by_band[band] += 1
        if callsign:
            correspondents.add(callsign)

    prev_month = None
    if month > 1:
        prev_month = (year, month - 1)
    elif month == 1:
        prev_month = (year - 1, 12)

    prev_count = by_month.get(prev_month, 0)
    current_count = by_month.get((year, month), 0)
    delta = current_count - prev_count

    month_name = calendar.month_name[month]
    prev_month_name = calendar.month_name[prev_month[1]]

    lines = [
        f"RadioLogbook — месячный отчёт",
        f"Месяц: {month_name} {year}",
        f"Связей в месяце: {current_count}",
        f"Уникальных корреспондентов: {len(correspondents)}",
    ]

    if prev_month is not None:
        lines.append(f"Прошлый месяц ({prev_month_name} {prev_month[0]}): {prev_count} связей")
        lines.append(f"Изменение: {delta:+d} ({delta:+.0f}%)")

    lines.append("По диапазонам:")
    for band, count in sorted(by_band.items(), key=lambda x: -x[1]):
        lines.append(f"  {band}: {count}")

    return "\n".join(lines)
