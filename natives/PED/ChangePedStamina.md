---
ns: PED
aliases: ["_CHANGE_PED_STAMINA"]
confidence: rage.tools exe-behaviour+list
---
## CHANGE_PED_STAMINA

```c
// 0x3F1794613C2B48AB
BOOL CHANGE_PED_STAMINA(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC75B0",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "RDR2 CHANGE_PED_STAMINA(Ped, float) -> BOOL, untaken; FUN_144beed10: stamina component FUN_1450dbe50, FUN_141971180 adds the amount to the stored value (VADDSS) and returns 1; called with _GET_PED_STAMINA/_GET_PED_MAX_STAMINA; sorts after CAN_PERSCHAR and before CLEAR_; the CHAL_MISSION_ADD_GOAL_PROGRESS_INT name two handlers later (context+layout, handler calls ped helper 0x144beec60) contradicts"
}
```
