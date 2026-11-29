# === Stage 13: Смена статуса ===
# Project: RadioLogbook
status_transitions = {
    "new": ["accepted", "rejected"],
    "accepted": ["rejected"],
    "rejected": [],
}

valid_reasons = {
    "rejected": ["dup", "invalid", "spam", "technical", "other"],
}


def is_transition_allowed(current, next):
    return next in status_transitions.get(current, [])


def validate_reason(status, reason):
    return reason in valid_reasons.get(status, [])


class Contact:
    def __init__(self, date, band, callsign, report, status="new", reason=None):
        self.date = date
        self.band = band
        self.callsign = callsign
        self.report = report
        self.status = status
        self.reason = reason

    def transition(self, next_status, reason=None):
        if not is_transition_allowed(self.status, next_status):
            raise ValueError(
                f"Недопустимый переход: {self.status} -> {next_status}"
            )
        if next_status == "rejected":
            if not validate_reason(self.status, reason):
                raise ValueError(
                    f"Недопустимая причина для статуса {self.status}: {reason}"
                )
        self.status = next_status
        self.reason = reason
        return self.status


if __name__ == "__main__":
    contact = Contact("2024-06-15", "20m", "UA1ABC", "59")
    print("Статус:", contact.status)
    contact.transition("accepted")
    print("Статус:", contact.status)
    contact.transition("rejected", "dup")
    print("Статус:", contact.status, "Причина:", contact.reason)
