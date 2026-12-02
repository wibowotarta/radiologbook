# === Stage 14: История изменений ===
# Project: RadioLogbook
from datetime import datetime


class Change:
    def __init__(self, changed_at, note):
        self.changed_at = datetime.strptime(changed_at, "%Y-%m-%d %H:%M:%S")
        self.note = note

    def __str__(self):
        return f"{self.changed_at.strftime('%Y-%m-%d %H:%M:%S')} — {self.note}"


class RadioContact:
    def __init__(self, date, band, callsign, report):
        self.date = date
        self.band = band
        self.callsign = callsign
        self.report = report
        self.changes = []

    def add_change(self, changed_at, note):
        self.changes.append(Change(changed_at, note))

    def edit(self, field, value):
        if field not in ("band", "callsign", "report"):
            raise ValueError("Изменять можно только band, callsign и report")
        self.__dict__[field] = value
        self.add_change(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), f"изменено поле {field}")

    def history(self):
        if not self.changes:
            return "История изменений пуста"
        return "\n".join(str(c) for c in reversed(self.changes))

    def __str__(self):
        return (
            f"Дата: {self.date}\n"
            f"Диапазон: {self.band}\n"
            f"Позывной: {self.callsign}\n"
            f"Рапорт: {self.report}\n"
            f"История:\n{self.history()}"
        )


if __name__ == "__main__":
    contact = RadioContact("2024-01-15", "20m", "UA1ABC", "59")
    contact.edit("band", "40m")
    contact.edit("report", "57")
    print(contact)
