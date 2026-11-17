# === Stage 7: Теги ===
# Project: RadioLogbook
import re


class Tag:
    def __init__(self, value):
        self.value = value.strip().lower()

    def __str__(self):
        return self.value

    def __eq__(self, other):
        if isinstance(other, Tag):
            return self.value == other.value
        if isinstance(other, str):
            return self.value == other.strip().lower()
        return NotImplemented

    def __hash__(self):
        return hash(self.value)

    def __repr__(self):
        return f"Tag({self.value!r})"


def normalize_tag(raw):
    cleaned = re.sub(r"\s+", " ", str(raw).strip())
    cleaned = re.sub(r"[^a-zа-яё0-9\s]", " ", cleaned, flags=re.IGNORECASE)
    return cleaned.strip()


class TagCollection:
    def __init__(self):
        self._tags = set()

    def add(self, raw):
        value = normalize_tag(raw)
        if not value:
            return False
        if value not in self._tags:
            self._tags.add(value)
            return True
        return False

    def remove(self, raw):
        value = normalize_tag(raw)
        if value and value in self._tags:
            self._tags.discard(value)
            return True
        return False

    def contains(self, raw):
        return normalize_tag(raw) in self._tags

    def search(self, query):
        query = normalize_tag(query)
        if not query:
            return []
        results = sorted(
            tag for tag in self._tags if query in tag
        )
        return results

    def all(self):
        return sorted(self._tags)

    def __contains__(self, raw):
        return self.contains(raw)

    def __len__(self):
        return len(self._tags)

    def __iter__(self):
        return iter(sorted(self._tags))

    def __repr__(self):
        return f"TagCollection({self.all()!r})"
