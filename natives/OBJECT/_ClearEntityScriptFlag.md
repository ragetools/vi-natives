---
ns: OBJECT
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_SCRIPT_FLAG

```c
// 0x93AB182059BE0264
BOOL _CLEAR_ENTITY_SCRIPT_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCE210",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_CLEAR_ENTITY_SCRIPT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143cea890(entity, bit): 145ed28f0 entity pointer, then 1436e44f0 on manager 0x1492e0490 clears bit n of the entity's multiword mask (entry dropped when zero); returns entity valid; the setter is 0xCE912BD152B1B563 (143cddbf0 -> 1436e4090), which sorts after SET_ENTITY_COORDS_NO_OFFSET_DEFERRED, hence ENTITY; scripts pass door objects (_GET_OBJECT_FROM_DOOR_HASH) with 0/1"
}
```
