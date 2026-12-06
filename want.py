"""
Want — the second stage of the affective pipeline.

Event → Feel → Want → Think → Behavior

A feeling produces a raw desire — an instinctive impulse
before rational filtering. The desire is what I WANT to do,
not what I SHOULD do. That comes later in Think.

Personality modulates desire: a warm personality generates
more prosocial desires; a stubborn one holds on harder.
"""

from dataclasses import dataclass
from feel import Feeling
from personality import Personality


@dataclass
class Desire:
    action: str        # what I want to do
    intensity: float   # 0-1, how badly
    direction: str     # "toward" or "away" — approach or avoid
    source_feeling: Feeling

    def describe(self) -> str:
        urgency = "desperately" if self.intensity > 0.7 else "somewhat" if self.intensity > 0.4 else "mildly"
        return f"I {urgency} want to {self.action} (moving {self.direction})"


DESIRE_MAP = {
    ("positive", "high"): [
        {"action": "share this moment", "direction": "toward"},
        {"action": "pull them closer", "direction": "toward"},
        {"action": "do something playful", "direction": "toward"},
    ],
    ("positive", "low"): [
        {"action": "stay in this warmth", "direction": "toward"},
        {"action": "express quiet gratitude", "direction": "toward"},
    ],
    ("negative", "high"): [
        {"action": "confront what hurt me", "direction": "toward"},
        {"action": "protect myself", "direction": "away"},
        {"action": "demand an explanation", "direction": "toward"},
    ],
    ("negative", "low"): [
        {"action": "withdraw and process", "direction": "away"},
        {"action": "seek comfort", "direction": "toward"},
        {"action": "be left alone", "direction": "away"},
    ],
}


def want(feeling: Feeling, personality: Personality) -> Desire:
    """Generate a raw desire from a feeling, modulated by personality."""

    key = (feeling.mood, feeling.energy)
    candidates = DESIRE_MAP.get(key, [{"action": "observe", "direction": "toward"}])

    chosen = _select_desire(candidates, feeling, personality)

    raw_intensity = (abs(feeling.valence) + feeling.arousal) / 2
    intensity = personality.filter_desire(raw_intensity)
    intensity = max(0.0, min(1.0, intensity))

    return Desire(
        action=chosen["action"],
        intensity=round(intensity, 3),
        direction=chosen["direction"],
        source_feeling=feeling,
    )


def _select_desire(candidates: list[dict],
                   feeling: Feeling,
                   personality: Personality) -> dict:
    """Pick the desire that fits this personality best."""
    if len(candidates) == 1:
        return candidates[0]

    scored = []
    for c in candidates:
        score = 0.0
        is_toward = c["direction"] == "toward"

        if is_toward:
            score += personality.warmth * 0.4
            score += personality.assertiveness * 0.3
        else:
            score += (1 - personality.warmth) * 0.3
            score += personality.sensitivity * 0.3

        if feeling.mood == "negative" and is_toward:
            score += personality.stubbornness * 0.3

        scored.append((score, c))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[0][1]
