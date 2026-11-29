---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_GAMEPLAY_RESPONSE_FLAG

```c
// 0x1E9DC3DD4AF70C88
void _SET_PED_GAMEPLAY_RESPONSE_FLAG(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD8ED0",
 "calls": 453,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_GAMEPLAY_RESPONSE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flag, bool, bool): FUN_142964ca0, same shape as 1EA2 on the bitset +0x2f8 of component FUN_144eda820, flags 0..23; sorts after 1EA2; meaning unknown"
}
```
