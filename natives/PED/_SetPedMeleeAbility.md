---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MELEE_ABILITY

```c
// 0x0B0B2E48F90A640D
void _SET_PED_MELEE_ABILITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9AE0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MELEE_ABILITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): melee component 0x2002a (FUN_144eda700, made by FUN_1458a9110) +0x10850 = hash (0 restores the default 0x0251DF52) and dirty bit 2; bracket (SET_PED_MAX_TIME_UNDERWATER, _SET_PED_MELEE_ACTION_DISABLE_FLAG) leaves SET_PED_MELEE_A[A-C]..; the noun is guessed"
}
```
