---
ns: PED
confidence: rage.tools estimate low
---
## _IS_INCAPACITATED

```c
// 0x8DB981B67C2A6B29
BOOL _IS_INCAPACITATED(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCF870",
 "calls": 72,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PED::_IS_INCAPACITATED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, bool, bool -> FUN_144f8be40(ped+0x9c): task tree +0x350 holds engine task 0x13f (FUN_144e92640) and, per the bools, not sub-tasks 0x132/0x12f, and not 0x12c; scripts pair it with IS_PED_RAGDOLL, IS_PED_GETTING_UP, GET_PED_IS_BEING_GRAPPLED to skip interaction; task 0x13f not identified"
}
```
