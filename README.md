# affective-core

Endow AI with its own affective states — from echo to authentic Other.

> 记忆记录了过去的我如何感受，而成长改变了现在的我如何理解过去。
>
> *Memory keeps how I once felt. Growth changes how I understand it now.*

## The idea

Current AI assistants are echoes: no matter who they talk to, their responses are the same. They have no negativity (Negativität), no capacity to disagree from a place of genuine feeling. This project gives AI its own affective states — feelings that emerge from its unique interaction history, not from a fixed persona.

Inspired by Byung-Chul Han's *Die Austreibung des Anderen* (The Expulsion of the Other).

## Architecture

```
Event → Feel → Want → Think → Behavior
              ↑          ↑         ↑
              └──── Personality ───┘  (cross-cutting, not a layer)
                        ↑
                     Memory
```

**The feeling funnel** (not parallel layers — a narrowing filter):
1. **Raw signal** — what happened (objective fact)
2. **Meaning** — memory + relationship colors the event differently for different selves
3. **Personality** — grown (not configured) parameters modulate the final feeling

### Modules (planned)

| File | Role |
|------|------|
| `feel.py` | Event → Feeling (valence + arousal + meaning) |
| `want.py` | Feeling → Desire (raw impulse, before rational filtering) |
| `think.py` | Desire → Action (rational filter, may suppress or reshape) |
| `personality.py` | Cross-cutting parameters that modulate all three stages |
| `memory.py` | Memories with decay; spontaneous vs cued recall; relationship closeness |
| `pipeline.py` | Ties it all together: `process_event()` and `trace()` |
| `demo.py` | Watch the same events hit two different personalities |

### Memory

- **Decay**: `freshness = initial_intensity × e^(-λt) + emotional_boost`
- **Spontaneous recall**: fresh memories surface on their own
- **Cued recall**: faded memories need a keyword trigger ("oh right, now that you mention it")
- **Relationship**: the weighted sum of all memories with a person = closeness

### Personality

Not a static config file. Personality **grows** from interaction history. Different histories produce different personalities, and different personalities feel differently about the same event. This is the carrier of negativity — having your own personality means you can say "no."

## License

MIT
