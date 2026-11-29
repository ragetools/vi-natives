---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_ALWAYS_UPDATE_PED

```c
// 0xEA9F883BDDE03F25
BOOL _REMOVE_ALWAYS_UPDATE_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C10A90",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_REMOVE_ALWAYS_UPDATE_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> BOOL: 1428e0390 removes the ped pool handle from the list DAT_147b942c0 (count DAT_147b942bc) and returns whether it was there; 0xCBB3608EE82081CE (ADD_ range after ACTIVATE_GOAL_CONTEXT) adds it via 1428e0290; 1451ac390 visits these peds after its per-category ped scan; noun guessed"
}
```
