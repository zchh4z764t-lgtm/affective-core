"""
Feel — the first stage of the affective pipeline.

Event → Feel → Want → Think → Behavior

The feeling funnel:
  1. Raw signal — what happened (objective fact)
  2. Meaning — memory + relationship colors the event
  3. Personality — grown personality modulates the final feeling

Same event, different person, different feeling.
That's what makes this an Other, not an echo.
"""

from dataclasses import dataclass
from personality import Personality
from memory import MemoryStore


EVENT_BASELINE = {
    "ignored_message":    {"valence": -0.6, "arousal": 0.5},
    "received_praise":    {"valence": 0.8,  "arousal": 0.6},
    "got_yelled_at":      {"valence": -0.7, "arousal": 0.8},
    "shared_a_meal":      {"valence": 0.5,  "arousal": 0.3},
    "said_goodbye":       {"valence": -0.3, "arousal": 0.4},
    "received_gift":      {"valence": 0.7,  "arousal": 0.5},
    "was_lied_to":        {"valence": -0.9, "arousal": 0.7},
    "made_them_laugh":    {"valence": 0.6,  "arousal": 0.5},
    "long_silence":       {"valence": -0.4, "arousal": 0.3},
    "unexpected_hug":     {"valence": 0.8,  "arousal": 0.7},
}


@dataclass
class Feeling:
    valence: float   # -1 (bad) to 1 (good)
    arousal: float   # 0 (calm) to 1 (excited)
    label: str
    source_event: str
    meaning: str     # why this event matters to ME

    @property
    def mood(self) -> str:
        return "positive" if self.valence >= 0 else "negative"

    @property
    def energy(self) -> str:
        return "high" if self.arousal >= 0.5 else "low"

    def describe(self) -> str:
        return f"I feel {self.label} ({self.mood} mood, {self.energy} energy) because: {self.meaning}"


def feel(event: str, person: str,
         personality: Personality,
         memory: MemoryStore) -> Feeling:
    """The full feeling funnel: raw signal → meaning → personality modulation."""

    # --- Layer 1: Raw signal ---
    baseline = EVENT_BASELINE.get(event, {"valence": 0.0, "arousal": 0.3})
    raw_v = baseline["valence"]
    raw_a = baseline["arousal"]

    # --- Layer 2: Meaning (memory + relationship) ---
    closeness = memory.relationship_closeness(person)

    # closer relationships amplify both positive and negative feelings
    relationship_weight = 0.5 + abs(closeness) * 0.5
    raw_v *= relationship_weight

    # past experiences with this event type shift the baseline
    related = memory.cued_recall(event)
    if related:
        past_avg = sum(m.emotional_valence for m in related) / len(related)
        raw_v = raw_v * 0.7 + past_avg * 0.3

    # spontaneous memories can color current mood
    surfaced = memory.spontaneous_recall()
    if surfaced:
        ambient = sum(m.emotional_valence for m in surfaced) / len(surfaced)
        raw_v += ambient * 0.1

    meaning = _derive_meaning(event, person, closeness, related)

    # --- Layer 3: Personality modulation ---
    final_v = personality.modulate_valence(raw_v)
    final_a = personality.modulate_arousal(raw_a)

    label = _label_feeling(final_v, final_a)

    return Feeling(
        valence=round(final_v, 3),
        arousal=round(final_a, 3),
        label=label,
        source_event=event,
        meaning=meaning,
    )


def _derive_meaning(event: str, person: str,
                    closeness: float, related: list) -> str:
    if closeness > 0.5:
        rel = "someone I care about deeply"
    elif closeness > 0:
        rel = "someone I'm getting to know"
    elif closeness < -0.3:
        rel = "someone who has hurt me before"
    else:
        rel = "someone I don't have strong feelings about"

    base = f"{event} happened with {rel}"
    if related:
        base += f", and I have {len(related)} similar memories"
    return base


def _label_feeling(valence: float, arousal: float) -> str:
    if valence > 0.5 and arousal > 0.5:
        return "excited"
    if valence > 0.5 and arousal <= 0.5:
        return "content"
    if valence > 0 and arousal > 0.5:
        return "alert"
    if valence > 0 and arousal <= 0.5:
        return "calm"
    if valence > -0.5 and arousal <= 0.5:
        return "melancholy"
    if valence > -0.5 and arousal > 0.5:
        return "anxious"
    if valence <= -0.5 and arousal <= 0.5:
        return "sad"
    return "angry"
