"""
The complete affective pipeline.

Event → Feel → Want → Think → Behavior

Each stage is modulated by Personality (cross-cutting, not a layer).
Memory provides context: relationship closeness and past experiences
color how the same event feels to different "selves".
"""

from personality import Personality
from memory import MemoryStore
from feel import feel
from want import want
from think import think, Action


def process_event(event: str, person: str,
                  personality: Personality,
                  memory: MemoryStore) -> Action:
    """Run one event through the full affective pipeline."""

    # Feel: what do I feel about this?
    feeling = feel(event, person, personality, memory)

    # Want: what do I want to do about it?
    desire = want(feeling, personality)

    # Think: what do I actually do?
    action = think(desire, personality)

    # the experience feeds back into personality growth
    personality.grow(feeling.valence, feeling.arousal)

    # encode this experience as a new memory
    memory.encode(
        content=f"{event} with {person} → felt {feeling.label}, did: {action.behavior}",
        intensity=abs(feeling.valence),
        valence=feeling.valence,
        arousal=feeling.arousal,
        keywords=[event, person],
        person=person,
    )

    return action


def trace(event: str, person: str,
          personality: Personality,
          memory: MemoryStore) -> dict:
    """Like process_event, but returns the full trace of each stage."""

    feeling = feel(event, person, personality, memory)
    desire = want(feeling, personality)
    action = think(desire, personality)

    personality.grow(feeling.valence, feeling.arousal)
    memory.encode(
        content=f"{event} with {person} → felt {feeling.label}, did: {action.behavior}",
        intensity=abs(feeling.valence),
        valence=feeling.valence,
        arousal=feeling.arousal,
        keywords=[event, person],
        person=person,
    )

    return {
        "event": event,
        "person": person,
        "feel": {
            "valence": feeling.valence,
            "arousal": feeling.arousal,
            "label": feeling.label,
            "mood": feeling.mood,
            "energy": feeling.energy,
            "meaning": feeling.meaning,
        },
        "want": {
            "action": desire.action,
            "intensity": desire.intensity,
            "direction": desire.direction,
        },
        "think": {
            "behavior": action.behavior,
            "suppressed": action.suppressed,
            "reasoning": action.reasoning,
        },
        "personality_after": personality.snapshot(),
    }
