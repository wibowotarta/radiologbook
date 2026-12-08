# === Stage 16: Общая сводка ===
# Project: RadioLogbook
import collections
from datetime import datetime


class Summary:
    def __init__(self):
        self.count = 0
        self.by_band = collections.Counter()
        self.latest = []

    def add(self, contact):
        self.count += 1
        band = contact.band
        self.by_band[band] += 1
        record = (contact.date, band, contact.call, contact.report)
        self.latest.append(record)
        self.latest.sort(key=lambda r: r[0], reverse=True)

    def distribution(self):
        return dict(sorted(self.by_band.items(), key=lambda kv: kv[1], reverse=True))

    def recent(self, n=5):
        return self.latest[:n]


def summarize(contacts):
    summary = Summary()
    for contact in contacts:
        summary.add(contact)
    return summary


class Contact:
    def __init__(self, date, band, call, report):
        self.date = date
        self.band = band
        self.call = call
        self.report = report
