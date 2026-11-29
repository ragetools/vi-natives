---
ns: PED
confidence: rage.tools estimate low
---
## _DELETE_AI_GROUP

```c
// 0xEB9443B72FDDEC28
void _DELETE_AI_GROUP(Any* p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF3530",
 "calls": 1503,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_DELETE_AI_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&groupHandle, bool): 1458061d0 removes every member (141a97720, event 0x1b2), destroys the group (141a0da20) and zeroes the handle; the noun is unsettled (see 9E92), and DISTANT_COP_CAR_SIRENS (4bf34e0, model-verified) just before would also exclude DELETE_ if it is right"
}
```
