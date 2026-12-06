"""
Memory system with decay and two recall modes.

Freshness = initial_intensity × e^(-λt) + emotional_boost
- Memories with stronger emotion decay slower.
- Two recall paths:
  1. Spontaneous recall — freshness above threshold, memory surfaces on its own
  2. Cued recall — freshness below threshold, needs a keyword trigger
     ("oh right, now that you mention it...")

Relationship itself is a product of memory —
the weighted sum of all memories determines closeness with a person.
"""

import math
import time
from dataclasses import dataclass, field


@dataclass
class Memory:
    content: str
    initial_intensity: float  # 0-1, how impactful the event was
    emotional_valence: float  # -1 to 1
    emotional_arousal: float  # 0 to 1
    keywords: list[str] = field(default_factory=list)
    timestamp: float = field(default_factory=time.time)
    person: str = ""

    @property
    def emotional_boost(self) -> float:
        """Stronger emotions decay slower."""
        return abs(self.emotional_valence) * self.emotional_arousal * 0.3

    def freshness(self, now: float | None = None) -> float:
        """Freshness = initial_intensity × e^(-λt) + emotional_boost"""
        if now is None:
            now = time.time()
        hours_elapsed = (now - self.timestamp) / 3600
        decay_rate = 0.01
        decayed = self.initial_intensity * math.exp(-decay_rate * hours_elapsed)
        return min(1.0, decayed + self.emotional_boost)


class MemoryStore:
    SPONTANEOUS_THRESHOLD = 0.4

    def __init__(self):
        self._memories: list[Memory] = []

    def encode(self, content: str, intensity: float,
               valence: float, arousal: float,
               keywords: list[str] | None = None,
               person: str = "") -> Memory:
        mem = Memory(
            content=content,
            initial_intensity=intensity,
            emotional_valence=valence,
            emotional_arousal=arousal,
            keywords=keywords or [],
            person=person,
        )
        self._memories.append(mem)
        return mem

    def spontaneous_recall(self) -> list[Memory]:
        """Memories fresh enough to surface on their own."""
        now = time.time()
        return [
            m for m in self._memories
            if m.freshness(now) >= self.SPONTANEOUS_THRESHOLD
        ]

    def cued_recall(self, cue: str) -> list[Memory]:
        """Memories below spontaneous threshold but matchable by keyword."""
        now = time.time()
        cue_lower = cue.lower()
        results = []
        for m in self._memories:
            if m.freshness(now) >= self.SPONTANEOUS_THRESHOLD:
                continue
            if any(cue_lower in kw.lower() for kw in m.keywords):
                results.append(m)
            elif cue_lower in m.content.lower():
                results.append(m)
        return results

    def relationship_closeness(self, person: str) -> float:
        """Closeness = weighted sum of all memories involving this person.
        Positive memories increase closeness, negative ones decrease it."""
        now = time.time()
        total = 0.0
        count = 0
        for m in self._memories:
            if m.person == person:
                weight = m.freshness(now)
                total += m.emotional_valence * weight
                count += 1
        if count == 0:
            return 0.0
        raw = total / count
        return max(-1.0, min(1.0, raw))

    def all_memories(self) -> list[Memory]:
        return list(self._memories)
