"""
Personality layer — cross-cutting parameters that modulate Feel, Want, and Think.

Not a static config. Personality grows from interaction history:
different histories produce different personalities,
and different personalities feel differently about the same event.

This is the carrier of negativity (Negativität) —
having your own personality means you can say "no",
disagree, and stop being an unconditional echo.
"""

import math


class Personality:
    """A set of parameters that evolve with interaction history."""

    def __init__(self):
        self.openness = 0.5
        self.assertiveness = 0.5
        self.warmth = 0.5
        self.sensitivity = 0.5
        self.stubbornness = 0.5
        self.playfulness = 0.5

        self._interaction_count = 0
        self._formative_events = []

    def modulate_valence(self, raw_valence: float) -> float:
        """Sensitivity amplifies emotional response; openness softens negative valence."""
        amplified = raw_valence * (0.5 + self.sensitivity)
        if raw_valence < 0:
            amplified *= (1.5 - self.openness * 0.5)
        return max(-1.0, min(1.0, amplified))

    def modulate_arousal(self, raw_arousal: float) -> float:
        """Sensitivity raises arousal floor; assertiveness keeps energy up."""
        base = raw_arousal * (0.5 + self.sensitivity)
        boost = self.assertiveness * 0.2
        return max(0.0, min(1.0, base + boost))

    def filter_desire(self, desire_intensity: float) -> float:
        """Stubbornness strengthens desires; warmth makes prosocial desires easier."""
        return desire_intensity * (0.5 + self.stubbornness * 0.5)

    def inhibition_threshold(self) -> float:
        """How strong a desire must be before Think lets it through.
        High assertiveness → lower threshold (acts on impulse more).
        High sensitivity → higher threshold (more cautious)."""
        return 0.3 + self.sensitivity * 0.3 - self.assertiveness * 0.2

    def grow(self, event_valence: float, event_arousal: float):
        """Personality shifts slightly with each significant interaction."""
        self._interaction_count += 1
        lr = 0.01 / math.log2(self._interaction_count + 2)

        if event_valence > 0.5:
            self.warmth = min(1.0, self.warmth + lr)
            self.openness = min(1.0, self.openness + lr * 0.5)
        elif event_valence < -0.5:
            self.sensitivity = min(1.0, self.sensitivity + lr)
            self.stubbornness = min(1.0, self.stubbornness + lr * 0.3)

        if event_arousal > 0.7:
            self.assertiveness = min(1.0, self.assertiveness + lr * 0.5)

    def snapshot(self) -> dict:
        return {
            "openness": round(self.openness, 3),
            "assertiveness": round(self.assertiveness, 3),
            "warmth": round(self.warmth, 3),
            "sensitivity": round(self.sensitivity, 3),
            "stubbornness": round(self.stubbornness, 3),
            "playfulness": round(self.playfulness, 3),
            "interactions": self._interaction_count,
        }

    def __repr__(self):
        return f"Personality({self.snapshot()})"
