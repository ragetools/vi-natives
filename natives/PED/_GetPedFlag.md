---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_FLAG

```c
// 0x25561F473062A7F5
BOOL _GET_PED_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC640",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, index) -> bool: comp FUN_144eda820, FUN_141323450 tests bit index in the mask +0x2f0[i/32] or +0x2f4 (next to the global flag masks +0x2f8 of _CLEAR_ALL_PED_GLOBAL_FLAGS); scripts test 20; sorts before 0xA037 and GET_PED_GRAPPLE_STATE"
}
```
