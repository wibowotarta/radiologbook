# === Stage 6: Текстовый поиск ===
# Project: RadioLogbook
import re


def normalize(text):
    return (text or "").strip().lower()


def build_search_pattern(pattern):
    escaped = re.escape(pattern)
    return re.compile("(?i)" + escaped)


def highlight_match(line, pattern):
    escaped = re.escape(pattern)
    regex = re.compile("(?i)" + escaped)
    if not regex.search(line):
        return line
    def _replace(match):
        return '<mark>' + match.group(0) + '</mark>'
    return regex.sub(_replace, line)


def find_callsign_in_text(text, callsign):
    text = normalize(text)
    callsign = normalize(callsign)
    if not callsign:
        return False
    return callsign in text


def find_callsigns_in_text(text, callsigns):
    text = normalize(text)
    return any(normalize(c) in text for c in callsigns if c)


def search_calls_by_pattern(calls, pattern):
    pattern = normalize(pattern)
    if not pattern:
        return list(calls)
    regex = build_search_pattern(pattern)
    return [c for c in calls if regex.search(c)]


def search_calls_by_prefix(calls, prefix):
    prefix = normalize(prefix)
    if not prefix:
        return list(calls)
    prefix = prefix.rstrip("*")
    return [c for c in calls if c.startswith(prefix)]


class CallsignIndex:
    def __init__(self, calls):
        self._calls = sorted(calls, key=str.lower)
        self._by_prefix = {}
        self._by_pattern = {}
        for c in self._calls:
            self._by_prefix.setdefault(c.lower(), []).append(c)
            for i in range(1, len(c) + 1):
                self._by_pattern.setdefault(c[:i].lower(), []).append(c)

    def __len__(self):
        return len(self._calls)

    def search(self, pattern):
        pattern = normalize(pattern)
        if not pattern:
            return list(self._calls)
        if pattern.endswith("*"):
            return sorted(self._by_prefix.get(pattern.rstrip("*").lower(), []), key=str.lower)
        results = []
        for i in range(1, len(pattern) + 1):
            results.extend(self._by_pattern.get(pattern[:i].lower(), []))
        return sorted(set(results), key=str.lower)

    def search_prefix(self, prefix):
        prefix = normalize(prefix)
        if not prefix:
            return list(self._calls)
        return sorted(self._by_prefix.get(prefix.rstrip("*").lower(), []), key=str.lower)
