---
ns: ENTITY
confidence: rage.tools estimate low
---
## _ADD_OWNED_ENTITY

```c
// 0xF9190E61D22BD052
Entity _ADD_OWNED_ENTITY(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C04AD0",
 "calls": 69,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "ENTITY::_ADD_OWNED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool, bool) -> 2-cell handle; 143c387e0 builds script command type 0x36 (1429eb070, entity id via 1429e11e0) and submits it to the current script handler (+0x378) via 141b258e0; used on pinned map entities and props before freezing them; bracket ADD_MODEL_TO_EVENT_MONITOR..ADD_OWNED_EXPLOSION"
}
```
