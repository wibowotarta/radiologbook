# === Stage 22: Текстовая гистограмма ===
# Project: RadioLogbook
import re
from collections import Counter


def normalize_callsign(callsign):
    callsign = callsign.strip()
    callsign = re.sub(r"[^A-Z0-9]", "", callsign.upper())
    if len(callsign) > 3:
        callsign = callsign[:3]
    return callsign


def build_callsign_histogram(callsigns, width=60):
    normalized = [normalize_callsign(c) for c in callsigns]
    normalized = [c for c in normalized if c]
    counts = Counter(normalized)
    top = counts.most_common(width)
    max_count = max((c for _, c in top), default=1)
    max_bar = max(1, max_count // 5 or 1)
    lines = [f"Распределение позывных (топ {len(top)}):"]
    for callsign, count in top:
        bar = "#" * (count // max_bar)
        lines.append(f"  {callsign:<10} {bar:<20} {count}")
    return "\n".join(lines)


def print_callsign_histogram(callsigns):
    print(build_callsign_histogram(callsigns))
