---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_FORCE_AIM

```c
// 0x5B0D5C1759968CEC
void _SET_PED_FORCE_AIM(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8DE0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_FORCE_AIM",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,bool): FUN_144be1260 writes bit 9 of +0x174 in the motion component (FUN_144d9f7c0); scripts set 1 after HIDE_PED_WEAPON_FOR_SCRIPTED_CUTSCENE(0)/SET_PLAYER_FORCED_AIM and before TASK_COMBAT_PED/TASK_COMBAT_HATED_TARGETS."
}
```
