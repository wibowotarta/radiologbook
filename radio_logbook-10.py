# === Stage 10: Слияние записей ===
# Project: RadioLogbook
import datetime


def merge_record(
    record,
    other,
    date_field="date",
    band_field="band",
    callsign_field="callsign",
    report_field="report",
):
    """Объединяет две записи «связь» и для каждого поля выбирает победителя.

    Победитель определяется по правилу, заданному в предикатах сравнения.
    Если правило не передано, используется значение из первой записи по умолчанию.
    """

    def pick_by_date(a, b):
        return a if a >= b else b

    def pick_by_band(a, b):
        bands = ["160m", "80m", "40m", "20m", "15m", "10m"]
        if a in bands and b in bands:
            return a if bands.index(a) < bands.index(b) else b
        return a if float(a) < float(b) else b

    def pick_by_callsign(a, b):
        return a if a.lower() <= b.lower() else b

    def pick_by_report(a, b):
        return a if int(a) >= int(b) else b

    fields = {
        date_field: pick_by_date,
        band_field: pick_by_band,
        callsign_field: pick_by_callsign,
        report_field: pick_by_report,
    }

    merged = dict(record)
    for field, strategy in fields.items():
        merged[field] = strategy(record.get(field), other.get(field))

    return merged


def merge_records(records, **kwargs):
    """Объединяет последовательно список записей «связь».

    Каждая следующая запись пересчитывает победителя для каждого поля.
    """
    if not records:
        raise ValueError("Недостаточно записей для объединения")
    if len(records) < 2:
        raise ValueError("Нужно объединить хотя бы две записи")

    result = records[0]
    for other in records[1:]:
        result = merge_record(result, other, **kwargs)
    return result


if __name__ == "__main__":
    first = {
        "date": "2025-01-02",
        "band": "20m",
        "callsign": "RU3ABC",
        "report": "599",
    }
    second = {
        "date": "2025-01-10",
        "band": "40m",
        "callsign": "UA1XYZ",
        "report": "579",
    }
    merged = merge_records([first, second])
    print(merged)
