# === Stage 20: Аномальные значения ===
# Project: RadioLogbook
import statistics


def find_anomalies(connections, field="signal", threshold_std=3.0):
    """
    Выявляет аномальные значения числового поля связи простым
    статистическим методом: отклонение от среднего более чем на
    заданное число стандартных отклонений (правило 3 sigma).

    connections: список словарей с числовыми значениями поля.
    Возвращает список кортежей (индекс, значение, z_score).
    """
    if not connections:
        return []

    values = [c[field] for c in connections if isinstance(c.get(field), (int, float))]
    if len(values) < 2:
        return []

    mean = statistics.mean(values)
    stdev = statistics.pstdev(values)
    if stdev == 0:
        return []

    anomalies = []
    for i, c in enumerate(connections):
        v = c.get(field)
        if isinstance(v, (int, float)):
            z = (v - mean) / stdev
            if abs(z) > threshold_std:
                anomalies.append((i, v, z))

    return anomalies


def find_anomalies_median(connections, field="signal", threshold_mad=3.0):
    """
    Выявляет аномалии через медиану и MAD (median absolute deviation).
    Более устойчив к выбросам, чем метод на основе среднего.
    Возвращает список кортежей (индекс, значение, отклонение).
    """
    if not connections:
        return []

    values = [c[field] for c in connections if isinstance(c.get(field), (int, float))]
    if len(values) < 3:
        return []

    median = statistics.median(values)
    abs_dev = [abs(v - median) for v in values]
    mad = statistics.median(abs_dev)
    if mad == 0:
        return []

    scale = 1.4826 * mad
    anomalies = []
    for i, c in enumerate(connections):
        v = c.get(field)
        if isinstance(v, (int, float)):
            deviation = abs(v - median) / scale
            if deviation > threshold_mad:
                anomalies.append((i, v, deviation))

    return anomalies
