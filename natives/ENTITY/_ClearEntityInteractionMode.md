---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_INTERACTION_MODE

```c
// 0x5F1BAD05D88F4B02
void _CLEAR_ENTITY_INTERACTION_MODE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C06220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_INTERACTION_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot<4) -> 142ff2730 -> 1440cbb40 on the same +0x1e0 block: clears the per-slot int at +0x70 that 0x47D1C2D7C2382381 sets (143c26c70 -> 142ff25e0 -> 1440cbb10 -> 1440ca840, values 0/1/2); clears sort ANIM < this < PROMPT exactly as setters 8414 < 47D1 < B814; MODE is a guess"
}
```
