---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_BEHAVIOUR_FLAG

```c
// 0x93FD186DEF384C9D
void _RESET_PED_BEHAVIOUR_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD4B70",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_BEHAVIOUR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, index -> FUN_144be4500: object at component FUN_144eda820 +0x110, FUN_143ba4430(obj, i < 0x13, 0) clears bit 2 of entry +0xe8 + i*0xc; 0xBB571B3FB0D89FC1 (ped, i, bool) is the setter through the same helper; indices 2, 4, 9, 10 used next to SET_ENTITY_PROOFS and target priority; what the 19 entries are is open; must sort below RESET_PED_BRAWLING_STYLE"
}
```
