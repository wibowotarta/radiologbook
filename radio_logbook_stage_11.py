# === Stage 11: Массовое обновление ===
# Project: RadioLogbook
import datetime
from dataclasses import dataclass, field
from typing import Callable, Iterable, List, Optional


@dataclass
class _DiffLine:
    index: int
    old_value: object
    new_value: object


@dataclass
class _Preview:
    affected_count: int
    total_count: int
    lines: List[_DiffLine] = field(default_factory=list)


def _coerce_date(value: object) -> datetime.date:
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        return datetime.date.fromisoformat(value.strip())
    raise ValueError(f"Недопустимая дата: {value!r}")


def _iter_pairs(iterable: Iterable) -> Iterable[tuple]:
    it = iter(iterable)
    for old in it:
        new = next(it, None)
        yield old, new


def _find_callsign(callsign: str, contacts: List[dict]) -> bool:
    return any(contact.get("callsign", "").strip().lower() == callsign.strip().lower()
               for contact in contacts)


def _find_band(band: str, contacts: List[dict]) -> bool:
    band = band.strip().lower()
    return any(str(contact.get("band", "")).strip().lower() == band
               for contact in contacts)


def _find_report_contains(report: str, contacts: List[dict]) -> bool:
    report = report.strip().lower()
    if not report:
        return False
    return any(report in str(contact.get("report", "")).strip().lower()
               for contact in contacts)


def _build_matcher(*filters: Callable[[dict], bool]) -> Callable[[dict], bool]:
    def match(contact: dict) -> bool:
        return all(f(contact) for f in filters)
    return match


def preview_updates(contacts: Iterable[dict],
                    filters: Iterable[Callable[[dict], bool]],
                    max_lines: int = 20) -> _Preview:
    contacts = list(contacts)
    matcher = _build_matcher(*filters)
    affected = [c for c in contacts if matcher(c)]
    preview = _Preview(affected_count=len(affected), total_count=len(contacts))
    for index, contact in enumerate(affected):
        for key, value in _iter_pairs(contact.items()):
            preview.lines.append(_DiffLine(index, value, value))
    if max_lines is not None and len(preview.lines) > max_lines:
        preview.lines = preview.lines[:max_lines]
    return preview


def apply_updates(contacts: List[dict],
                  updates: List[dict],
                  filters: Iterable[Callable[[dict], bool]]) -> int:
    matcher = _build_matcher(*filters)
    for update in updates:
        for key, value in update.items():
            if key == "date":
                value = _coerce_date(value)
        changed = 0
        for contact in contacts:
            if matcher(contact):
                contact.update(update)
                changed += 1
        return changed
