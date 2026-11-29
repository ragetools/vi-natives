---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_OBJECT_THROWABLE

```c
// 0x1FC35DBBC3E4B1EF
BOOL _IS_OBJECT_THROWABLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD40A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_OBJECT_THROWABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object) -> bool: CObject resolver 14133bbd0, then 144e8f2f0 tests its 128-bit type mask against the constant DAT_1492dfb50; story000 asks it (with 0xB462) about the object _GET_ENTITY_COLLIDING_ENTITY returns for a perschar ped; the word is a guess, the run restarts at IS_AIM_CAM_ACTIVE so it sorts after _IS_DOOR_OPEN"
}
```
