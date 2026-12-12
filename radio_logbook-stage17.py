# === Stage 17: Недельный отчёт ===
# Project: RadioLogbook
from datetime import datetime, timedelta


def _parse_date(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None


def _format_date(date):
    return date.strftime("%d.%m.%Y")


def _band_label(band):
    try:
        return {
            "160": "160 м",
            "80": "80 м",
            "60": "60 м",
            "40": "40 м",
            "30": "30 м",
            "20": "20 м",
            "17": "17 м",
            "15": "15 м",
            "12": "12 м",
            "10": "10 м",
            "6": "6 м",
            "2": "2 м",
            "70": "70 см",
            "23": "23 см",
            "24": "24 см",
            "33": "33 см",
        }[band]
    except KeyError:
        return str(band)


def _group_band(band):
    try:
        return {
            "160": "HF", "80": "HF", "60": "HF", "40": "HF", "30": "HF",
            "20": "HF", "17": "HF", "15": "HF", "12": "HF", "10": "HF",
            "6": "HF", "2": "HF", "70": "VHF", "23": "UHF", "24": "UHF",
            "33": "UHF",
        }[band]
    except KeyError:
        return "Другое"


def weekly_report(records, start_date, end_date):
    start = _parse_date(start_date)
    end = _parse_date(end_date)
    if start is None or end is None:
        raise ValueError("Неверный формат даты")
    if end < start:
        return ""

    weeks = []
    current = start
    while current <= end:
        end_of_week = current + timedelta(days=6)
        weeks.append((current, end_of_week))
        current = end_of_week + timedelta(days=1)

    lines = ["Недельный отчёт по связям", "=" * 60, ""]

    for index, (week_start, week_end) in enumerate(weeks, start=1):
        lines.append(f"Неделя {index}: {_format_date(week_start)} - {_format_date(week_end)}")
        lines.append("-" * 60)

        week_records = [
            r for r in records
            if week_start <= _parse_date(r["date"]) <= week_end
        ]

        lines.append(f"Всего связей: {len(week_records)}")

        band_counts = {}
        for record in week_records:
            band = str(record["band"]).strip()
            band_counts[band] = band_counts.get(band, 0) + 1

        if band_counts:
            lines.append("")
            lines.append("Связи по диапазонам:")
            lines.append(f"{'Диапазон':<10} {'Группа':<8} {'Связей':<8}")
            lines.append(f"{'-'*10:<10} {'-'*8:<8} {'-'*8:<8}")
            for band in sorted(band_counts, key=lambda b: _group_band(b)):
                label = _band_label(band)
                lines.append(f"{label:<10} {_group_band(band):<8} {band_counts[band]:<8}")

        correspondent_counts = {}
        for record in week_records:
            callsign = record["callsign"].strip()
            correspondent_counts[callsign] = correspondent_counts.get(callsign, 0) + 1

        if correspondent_counts:
            lines.append("")
            lines.append("Топ корреспондентов:")
            lines.append(f"{'Позывной':<15} {'Связей':<8}")
            lines.append(f"{'-'*15:<15} {'-'*8:<8}")
            for callsign, count in sorted(
                correspondent_counts.items(),
                key=lambda x: (-x[1], x[0]),
            )[:10]:
                lines.append(f"{callsign:<15} {count:<8}")

        lines.append("")

    return "\n".join(lines)


def format_report_text(report_lines):
    return "\n".join(report_lines)


if __name__ == "__main__":
    sample = [
        {"date": "2024-06-03", "band": "20", "callsign": "UA1ABC", "qso": "59"},
        {"date": "2024-06-05", "band": "40", "callsign": "UA2DEF", "qso": "57"},
        {"date": "2024-06-10", "band": "20", "callsign": "UA1ABC", "qso": "59"},
        {"date": "2024-06-12", "band": "17", "callsign": "UA3GHI", "qso": "59"},
    ]
    print(weekly_report(sample, "2024-06-01", "2024-06-30"))
