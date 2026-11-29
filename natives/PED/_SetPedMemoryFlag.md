---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MEMORY_FLAG

```c
// 0xA57AD1B55EB4E1D8
void _SET_PED_MEMORY_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9E10",
 "calls": 214,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MEMORY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flag): FUN_144be05c0 ORs bit flag into +0x628 of component 0x2002a (FUN_1458a9110 creates it; the same component holds the action-disable sets +0x610/+0x620), dirty bit 8, no clear path; word still guessed"
}
```
