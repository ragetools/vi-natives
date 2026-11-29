---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTABLE

```c
// 0xCE912BD152B1B563
BOOL _SET_ENTITY_INTERACTABLE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD73B0",
 "calls": 47,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity (FUN_145ed28f0), int -> FUN_1436e4090(DAT_1492e0490, entity, value), returns whether the entity resolved; DAT_1492e0490 belongs to the 0x140c8xxxx system the door component reaches (+0x40 +0x18 -> FUN_140c82270); scripts call it on door objects from _GET_OBJECT_FROM_DOOR_HASH with 0/1 beside _SET_DOOR_FLAG 32768; meaning a guess"
}
```
