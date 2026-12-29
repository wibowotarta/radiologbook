# === Stage 24: Сравнение периодов ===
# Project: RadioLogbook
def compare_periods(logbook, period_a, period_b):
    """Сравнивает два периода журнала по ключевым показателям.

    period_a и period_b — это либо строки вида "YYYY-MM" или "YYYY-MM-DD",
    либо кортежи (start, end) с такими же строками. Возвращает словарь
    со сравнением показателей.
    """
    def normalize(period):
        if isinstance(period, tuple):
            return period[0], period[1]
        return period, period

    start_a, end_a = normalize(period_a)
    start_b, end_b = normalize(period_b)

    def in_range(date, start, end):
        if start == end:
            return date == start
        return start <= date <= end

    def count_contacts(period):
        start, end = normalize(period)
        count = 0
        for contact in logbook.contacts:
            date = contact.date
            if in_range(date, start, end):
                count += 1
        return count

    def count_unique_callers(period):
        start, end = normalize(period)
        callers = set()
        for contact in logbook.contacts:
            date = contact.date
            if in_range(date, start, end):
                callers.add(contact.call_sign)
        return callers

    def count_bands(period):
        start, end = normalize(period)
        bands = set()
        for contact in logbook.contacts:
            date = contact.date
            if in_range(date, start, end):
                bands.add(contact.band)
        return bands

    def count_confirmations(period):
        start, end = normalize(period)
        count = 0
        for confirmation in logbook.confirmations:
            date = confirmation.date
            if in_range(date, start, end):
                count += 1
        return count

    a_contacts = count_contacts(period_a)
    b_contacts = count_contacts(period_b)
    a_callers = count_unique_callers(period_a)
    b_callers = count_unique_callers(period_b)
    a_bands = count_bands(period_a)
    b_bands = count_bands(period_b)
    a_confirmations = count_confirmations(period_a)
    b_confirmations = count_confirmations(period_b)

    return {
        "total_contacts": {
            "period_a": a_contacts,
            "period_b": b_contacts,
            "difference": a_contacts - b_contacts,
        },
        "unique_callers": {
            "period_a": len(a_callers),
            "period_b": len(b_callers),
            "difference": len(a_callers) - len(b_callers),
        },
        "bands": {
            "period_a": sorted(a_bands),
            "period_b": sorted(b_bands),
            "difference": sorted(a_bands - b_bands),
        },
        "confirmations": {
            "period_a": a_confirmations,
            "period_b": b_confirmations,
            "difference": a_confirmations - b_confirmations,
        },
    }
