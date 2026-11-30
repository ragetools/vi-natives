---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MELEE_ABILITY

```c
// 0x0B0B2E48F90A640D
void _SET_PED_MELEE_ABILITY(Ped p0, int p1);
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
 "estimate_evidence": "(ped,hash): FUN_144be0af0 stores the hash at +0x10850 of the melee component (created via the _SET_PED_BRAWLING_STYLE helper; 0 restores the default 0x0251DF52) with dirty bit 2 and updates an IK pose by it; scripts call it beside _SET_PED_BRAWLING_STYLE."
}
```
