# === Stage 26: Взвешенный рейтинг ===
# Project: RadioLogbook
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class WeightedScore:
    weights: Dict[str, float] = field(default_factory=dict)
    components: Dict[str, float] = field(default_factory=dict)

    def add_component(self, name: str, value: float) -> None:
        self.components[name] = float(value)

    def total(self) -> float:
        total = 0.0
        for name, value in self.components.items():
            weight = self.weights.get(name, 0.0)
            total += weight * value
        return total


def normalize(values: List[float]) -> List[float]:
    if not values:
        return []
    maximum = max(values)
    if maximum <= 0:
        return [0.0 for _ in values]
    return [value / maximum for value in values]


def rank_scores(scores: List[WeightedScore]) -> List[Tuple[WeightedScore, float]]:
    scored = [(score, score.total()) for score in scores]
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored


def build_scores(
    raw: Dict[str, Dict[str, float]], weights: Dict[str, float]
) -> List[WeightedScore]:
    normalized = normalize(list(raw.values()))
    scores: List[WeightedScore] = []
    for index, entry in enumerate(raw.values()):
        score = WeightedScore(weights=weights)
        for name, value in entry.items():
            score.add_component(name, normalized[index] * value)
        scores.append(score)
    return scores
