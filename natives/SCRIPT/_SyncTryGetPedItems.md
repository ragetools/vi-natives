---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_TRY_GET_PED_ITEMS

```c
// 0x067B9E561DF371FB
BOOL _SYNC_TRY_GET_PED_ITEMS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_TRY_GET_PED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped (CPed check), &managed array) -> bool; caller returns on false; placeholder after x12's 0x5D7F"
}
```
