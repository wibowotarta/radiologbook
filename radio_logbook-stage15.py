# === Stage 15: Просмотр истории ===
# Project: RadioLogbook
import datetime


class RadioLogbook:
    """Радиолюбительский журнал: связи, позывные, диапазоны и подтверждения."""

    def __init__(self):
        self.__connections = []
        self.__call_signs = {}
        self.__bands = {}

    def add_connection(self, date, band, call_sign, report):
        self.__call_signs[call_sign] = call_sign
        self.__bands[band] = band
        self.__connections.append(Connection(date, band, call_sign, report))
        return self

    def get_connection_history(self, connection_id):
        return self._get_connection_history(connection_id)

    def _get_connection_history(self, connection_id):
        for connection in self.__connections:
            if connection.id == connection_id:
                return self._format_connection_history(connection)
        return None

    def _format_connection_history(self, connection):
        return (
            f"Связь #{connection.id}\n"
            f"Дата: {connection.date.strftime('%d.%m.%Y')}\n"
            f"Диапазон: {connection.band}\n"
            f"Позывной: {connection.call_sign}\n"
            f"Рапорт: {connection.report}"
        )


class Connection:
    """Связь: дата, диапазон, позывной, рапорт."""

    def __init__(self, date, band, call_sign, report):
        self.date = date
        self.band = band
        self.call_sign = call_sign
        self.report = report
        self.id = len(_get_connection_ids()) + 1


def _get_connection_ids():
    return list(range(1, 1000))


if __name__ == "__main__":
    logbook = RadioLogbook()
    logbook.add_connection(
        datetime.datetime(2024, 1, 15, 10, 30),
        "14 MHz",
        "UA1ABC",
        "599",
    )
    logbook.add_connection(
        datetime.datetime(2024, 1, 16, 14, 45),
        "20 MHz",
        "UA2DEF",
        "59",
    )

    history = logbook.get_connection_history(1)
    if history:
        print(history)
    else:
        print("Связь не найдена")
