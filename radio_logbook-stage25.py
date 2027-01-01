# === Stage 25: Связи по диапазонам ===
# Project: RadioLogbook
from collections import Counter


def analyze_by_band(connections):
    """Группирует связи по диапазону и возвращает подсчёт для каждого диапазона."""
    band_counter = Counter()
    for connection in connections:
        band = connection.get("band")
        if band:
            band_counter[band] += 1
    return dict(band_counter)


def analyze_by_mode(connections):
    """Группирует связи по виду модуляции и возвращает подсчёт для каждого вида."""
    mode_counter = Counter()
    for connection in connections:
        mode = connection.get("mode")
        if mode:
            mode_counter[mode] += 1
    return dict(mode_counter)


def analyze_connections(connections):
    """
    Возвращает словарь со сводкой по связям:
    - 'bands': подсчёт связей по диапазонам
    - 'modes': подсчёт связей по видам модуляции
    """
    if not connections:
        return {"bands": {}, "modes": {}}
    return {
        "bands": analyze_by_band(connections),
        "modes": analyze_by_mode(connections),
    }
