---
ns: PED
aliases: ["_SET_TASK_FOLLOW_TARGET_FLAG"]
confidence: rage.tools estimate low
---
## _SET_PED_SUPPRESS_LOW_LOD_RAGDOLL

```c
// 0x295DD86469A6A4C9
void _SET_PED_SUPPRESS_LOW_LOD_RAGDOLL(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDBA80",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_SUPPRESS_LOW_LOD_RAGDOLL",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf340: ped component 5 (FUN_144fab120) +0x12d = value, +0x12e = 0. Set to 1 right after TASK_GO_TO_ENTITY on a tagged ped and to 0 at setup; meaning unconfirmed."
}
```
