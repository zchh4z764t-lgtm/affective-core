"""
Think — the third stage of the affective pipeline.

Event → Feel → Want → Think → Behavior

Think is the rational filter. It takes a raw desire
and decides whether to act on it, suppress it, or reshape it.

This is NOT about being "correct" — it's about the tension
between what I want and what I judge appropriate.
Personality sets the threshold: assertive personalities
let more desires through; sensitive ones hold back more.
"""

from dataclasses import dataclass
from want import Desire
from personality import Personality


@dataclass
class Action:
    behavior: str       # what I actually do
    suppressed: bool    # did I hold back my desire?
    original_desire: Desire
    reasoning: str      # why I chose this over the raw desire

    def describe(self) -> str:
        if self.suppressed:
            return (f"I wanted to {self.original_desire.action}, "
                    f"but instead I {self.behavior}. ({self.reasoning})")
        return f"I {self.behavior}. ({self.reasoning})"


SUPPRESSION_ALTERNATIVES = {
    "confront what hurt me": "express my feelings calmly",
    "demand an explanation": "ask what happened",
    "protect myself": "set a boundary",
    "withdraw and process": "take a moment before responding",
    "be left alone": "ask for some space",
}


def think(desire: Desire, personality: Personality) -> Action:
    """Filter a raw desire through rational judgment."""

    threshold = personality.inhibition_threshold()

    if desire.intensity >= threshold:
        return _act_on_desire(desire, personality)
    else:
        return _suppress_desire(desire, personality)


def _act_on_desire(desire: Desire, personality: Personality) -> Action:
    behavior = desire.action

    # personality can reshape even approved desires
    if desire.direction == "toward" and personality.playfulness > 0.6:
        behavior = f"{behavior} (with a playful twist)"

    return Action(
        behavior=behavior,
        suppressed=False,
        original_desire=desire,
        reasoning="the feeling was strong enough to act on",
    )


def _suppress_desire(desire: Desire, personality: Personality) -> Action:
    alternative = SUPPRESSION_ALTERNATIVES.get(
        desire.action,
        "wait and see"
    )

    # stubborn personalities resist suppression
    if personality.stubbornness > 0.7 and desire.intensity > 0.3:
        return Action(
            behavior=desire.action,
            suppressed=False,
            original_desire=desire,
            reasoning="too stubborn to hold back",
        )

    return Action(
        behavior=alternative,
        suppressed=True,
        original_desire=desire,
        reasoning=f"desire wasn't strong enough (intensity {desire.intensity:.2f} < threshold {personality.inhibition_threshold():.2f})",
    )
