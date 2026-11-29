---
ns: ENTITY
confidence: rage.tools estimate low
---
## _FORCE_ENTITY_BREAK_APART_FROM_ENTITY

```c
// 0xBE5376C2EC43A6CC
void _FORCE_ENTITY_BREAK_APART_FROM_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C08900",
 "calls": 24,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_FORCE_ENTITY_BREAK_APART_FROM_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, entity) -> 142fa09a0: fragment inst of the first, component event 0x37, 14149a140 child breaks, impulse direction from the second entity's position +0x70. Called after BREAK_ALL_OBJECT_FRAGMENT_BONES(obj) and on hidden entities with PLAYER_PED_ID"
}
```
