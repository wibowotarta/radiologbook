# === Stage 8: Группировка ===
# Project: RadioLogbook
def group_by_band(connections):
    grouped = {}
    for conn in connections:
        band = conn['band']
        grouped.setdefault(band, []).append(conn)
    return grouped


def count_by_band(connections):
    counts = {}
    for conn in connections:
        band = conn['band']
        counts[band] = counts.get(band, 0) + 1
    return counts


def summarize_bands(connections):
    report = []
    for band, group in sorted(count_by_band(connections).items()):
        report.append((band, len(group)))
    return report


def display_band_summary(connections):
    summary = summarize_bands(connections)
    if not summary:
        print("Нет связей по диапазонам.")
        return
    for band, amount in summary:
        print(f"Диапазон {band}: {amount} связ(e/ей)")


def find_band(connections, band_name):
    return [conn for conn in connections if conn['band'] == band_name]
