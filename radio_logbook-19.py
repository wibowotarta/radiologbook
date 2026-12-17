# === Stage 19: Скользящее среднее ===
# Project: RadioLogbook
import statistics
from collections import defaultdict


def add_connection(conn_id, date, band, callsign, report, **extra):
    return {
        "id": conn_id,
        "date": date,
        "band": band,
        "callsign": callsign,
        "report": report,
        **extra,
    }


def build_connection_store(connections):
    store = defaultdict(list)
    for connection in connections:
        key = (connection["date"], connection["band"])
        store[key].append(connection)
    return store


def collect_numeric_values(connection_store, field_name="report"):
    values = []
    for connections in connection_store.values():
        for connection in connections:
            value = connection.get(field_name)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                values.append(value)
    return values


def moving_average(values, window=7):
    if not values:
        return []
    if window <= 1:
        return list(values)
    if window > len(values):
        window = len(values)
    averages = []
    for i in range(len(values) - window + 1):
        chunk = values[i : i + window]
        averages.append(statistics.mean(chunk))
    return averages


def overall_moving_average(connection_store, field_name="report", window=7):
    values = collect_numeric_values(connection_store, field_name)
    return moving_average(values, window)


def moving_average_by_band(connection_store, field_name="report", window=7):
    bands = defaultdict(list)
    for connections in connection_store.values():
        for connection in connections:
            value = connection.get(field_name)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                bands[connection["band"]].append(value)
    result = {}
    for band, values in bands.items():
        result[band] = moving_average(values, window)
    return result


def moving_average_by_date(connection_store, field_name="report", window=7):
    dates = defaultdict(list)
    for connections in connection_store.values():
        for connection in connections:
            value = connection.get(field_name)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                dates[connection["date"]].append(value)
    result = {}
    for date, values in dates.items():
        result[date] = moving_average(values, window)
    return result
