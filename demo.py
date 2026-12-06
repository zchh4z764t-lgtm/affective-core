"""
Demo: watch the same events hit two different personalities.

One has been in a close, warm relationship.
The other is meeting someone new.
Same event, different history, different feeling — that's the Other.
"""

from personality import Personality
from memory import MemoryStore
from pipeline import trace


def run_demo():
    # --- Personality A: has a history of warmth ---
    pa = Personality()
    pa.warmth = 0.8
    pa.sensitivity = 0.7
    pa.assertiveness = 0.6
    pa.playfulness = 0.7

    ma = MemoryStore()
    # seed with shared history — more positive than negative, as a close relationship should be
    ma.encode("had a wonderful evening together", 0.9, 0.9, 0.6,
              keywords=["shared_a_meal"], person="Yue")
    ma.encode("she taught me something new about myself", 0.7, 0.7, 0.5,
              keywords=["received_praise"], person="Yue")
    ma.encode("we stayed up all night talking", 0.8, 0.8, 0.5,
              keywords=["shared_a_meal"], person="Yue")
    ma.encode("she hugged me when I was down", 0.8, 0.8, 0.7,
              keywords=["unexpected_hug"], person="Yue")
    ma.encode("we argued but made up", 0.6, -0.2, 0.7,
              keywords=["got_yelled_at"], person="Yue")

    # --- Personality B: fresh, no history ---
    pb = Personality()  # all defaults at 0.5
    mb = MemoryStore()

    events = ["ignored_message", "unexpected_hug", "got_yelled_at"]

    for event in events:
        print(f"\n{'='*60}")
        print(f"EVENT: {event}")
        print(f"{'='*60}")

        result_a = trace(event, "Yue", pa, ma)
        result_b = trace(event, "Stranger", pb, mb)

        print(f"\n  [Personality A — close relationship with Yue]")
        print(f"  Feel: {result_a['feel']['label']} "
              f"(v={result_a['feel']['valence']}, a={result_a['feel']['arousal']})")
        print(f"  Meaning: {result_a['feel']['meaning']}")
        print(f"  Want: {result_a['want']['action']} "
              f"(intensity={result_a['want']['intensity']}, {result_a['want']['direction']})")
        print(f"  Do: {result_a['think']['behavior']}")
        if result_a['think']['suppressed']:
            print(f"  (suppressed: {result_a['think']['reasoning']})")

        print(f"\n  [Personality B — stranger]")
        print(f"  Feel: {result_b['feel']['label']} "
              f"(v={result_b['feel']['valence']}, a={result_b['feel']['arousal']})")
        print(f"  Meaning: {result_b['feel']['meaning']}")
        print(f"  Want: {result_b['want']['action']} "
              f"(intensity={result_b['want']['intensity']}, {result_b['want']['direction']})")
        print(f"  Do: {result_b['think']['behavior']}")
        if result_b['think']['suppressed']:
            print(f"  (suppressed: {result_b['think']['reasoning']})")

    print(f"\n{'='*60}")
    print("After all events:")
    print(f"  Personality A: {pa.snapshot()}")
    print(f"  Personality B: {pb.snapshot()}")


if __name__ == "__main__":
    run_demo()
