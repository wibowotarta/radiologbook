# === Stage 21: Топ записей ===
# Project: RadioLogbook
def top_n_by_field(records, field, n):
    """
    Возвращает список из первых n записей, отсортированных по полю field.
    Сортировка: по возрастанию даты, затем по позывному.
    Поле field — строка, содержащая имя атрибута связи.
    """
    def sort_key(record):
        value = getattr(record, field, None)
        if isinstance(value, str):
            return (value[:4], value[5:7], value[8:10], record.callsign.lower())
        return (value, record.callsign.lower())
    return sorted(records, key=sort_key)[:n]
