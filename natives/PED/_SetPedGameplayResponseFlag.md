---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_GAMEPLAY_RESPONSE_FLAG

```c
// 0x1E9DC3DD4AF70C88
void _SET_PED_GAMEPLAY_RESPONSE_FLAG(Ped p0, int p1, BOOL p2, BOOL p3);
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
 "estimate_evidence": "(ped,flag,bool,bool): FUN_144be11f0, same shape as 0x1EA2 on the bitset +0x2f8 of component 0x20; scripts set flags 0..23 on the player in groups (2,9,11,12,13,7). Meaning of the bits unknown."
}
```
