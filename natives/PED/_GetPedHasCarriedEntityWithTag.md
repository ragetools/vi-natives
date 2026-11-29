---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_HAS_CARRIED_ENTITY_WITH_TAG

```c
// 0x9B018BA07C9BDEA3
BOOL _GET_PED_HAS_CARRIED_ENTITY_WITH_TAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_HAS_CARRIED_ENTITY_WITH_TAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, index) -> bool: FUN_1412d1470(ped, index, 0, 1) reads entity tags (FUN_1401e8190/FUN_1401e85d0) and the entity list FUN_14522cfa0 that 0x8030 uses; player with 3; placeholder words"
}
```
