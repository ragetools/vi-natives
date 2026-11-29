---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_PED_POPULATION_IN_POP_CONTROL_SPHERE

```c
// 0xE651EE13D1357758
void _UPDATE_PED_POPULATION_IN_POP_CONTROL_SPHERE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDCC30",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_UPDATE_PED_POPULATION_IN_POP_CONTROL_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): FUN_144bdd900 stores DAT_14a9e8acc, the byte FUN_1413001c0 clears together with 0xB9C4's count when the pop control sphere is cleared; the one call sets 1 right after _SET_POP_CONTROL_SPHERE; bracket UPDATE_NAVMESH_BLOCKING_OBJECT < x < 0x6432 (_UPDATE_PERSCHAR_FROM_PED low); verb a guess"
}
```
