# === Stage 23: Прогноз сроков ===
# Project: RadioLogbook
import datetime
from statistics import median


class Interval:
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def days(self):
        return (self.end - self.start).days


def forecast_intervals(connections):
    intervals = []

    for conn in connections:
        dates = []
        for date_str in conn.get("dates", []):
            try:
                dates.append(datetime.datetime.strptime(date_str, "%Y-%m-%d").date())
            except ValueError:
                continue

        if len(dates) < 2:
            continue

        intervals.append(Interval(dates[0], dates[-1]))

    if not intervals:
        return []

    lengths = sorted(interval.days() for interval in intervals)
    typical = median(lengths)

    last = None
    for conn in connections:
        dates = []
        for date_str in conn.get("dates", []):
            try:
                dates.append(datetime.datetime.strptime(date_str, "%Y-%m-%d").date())
            except ValueError:
                continue
        if dates:
            last = dates[-1]

    if last is None:
        return []

    return [Interval(last, last + datetime.timedelta(days=typical))]
