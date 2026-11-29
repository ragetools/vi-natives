---
ns: PHYSICS
confidence: rage.tools estimate low
---
## _ROPE_ENABLE_ENTITY_ROPE

```c
// 0xF656890D1D777DA0
void _ROPE_ENABLE_ENTITY_ROPE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04461690",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PHYSICS::_ROPE_ENABLE_ENTITY_ROPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, bool): 144480080(entity, 1) gets or creates the entity's rope manager (141c150d0, +0x10) and calls 144480140(mgr, hash, 1, bool), the per-entity form of 0x1B66; discoverables passes (object, 0x04FBEAE9, 1) before SET_OBJECT_TINT_INDEX / ACTIVATE_PHYSICS"
}
```
