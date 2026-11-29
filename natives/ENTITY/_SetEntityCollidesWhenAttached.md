---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_COLLIDES_WHEN_ATTACHED

```c
// 0xFA37CC1E975D99EE
void _SET_ENTITY_COLLIDES_WHEN_ATTACHED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13470",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_COLLIDES_WHEN_ATTACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): FUN_143c27c50 -> component FUN_144efd450; when its byte +0x14c is set, bit 0 of +0x150 = BOOL; both call sites pass 1 right after ATTACH_ENTITY_TO_ENTITY (a heli on a ship, props on a vehicle); bracket _SET_ENTITY_CARRYING_FLAG..SET_ENTITY_COLLISION; meaning guessed from those sites"
}
```
