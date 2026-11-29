---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_CARRYING_ENTITY

```c
// 0xDBA0C219686F9FE8
BOOL _GET_IS_CARRYING_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B190",
 "calls": 176,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_CARRYING_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bracket tightens to GET_IS_ANIMAL..GET_IS_PREDATOR (model-verified-medium, 3c0b3d0) with 7F09 before and C422, 386E, 78CF, CE42, 5797 after; reads byte +0x134 of the carry component (FUN_144f3f020); meaning of the byte unsettled"
}
```
