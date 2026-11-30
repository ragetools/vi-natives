---
ns: ENTITY
aliases: ["_SET_ENTITY_INTERACTABLE"]
confidence: rage.tools estimate low
---
## _SET_ENTITY_USE_FAR_DRAW

```c
// 0xCE912BD152B1B563
BOOL _SET_ENTITY_USE_FAR_DRAW(Entity p0, int p1);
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
 "estimate": "ENTITY::_SET_ENTITY_USE_FAR_DRAW",
 "estimate_confidence": "low",
 "estimate_evidence": "object -> drawable entry, then sets bit (flag) in that entity's bitmask inside system 0x1492e0490 (same system 0x2F61 toggles); returns whether the entity resolved; scripts pass _GET_OBJECT_FROM_DOOR_HASH objects with 1. Meaning of the bit guessed."
}
```
