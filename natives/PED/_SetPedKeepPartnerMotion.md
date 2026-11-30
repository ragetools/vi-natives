---
ns: PED
aliases: ["_SET_PED_KEEP_ANIM_SCENE"]
confidence: rage.tools estimate low
---
## _SET_PED_KEEP_PARTNER_MOTION

```c
// 0xBFAF3D9680FAF84A
void _SET_PED_KEEP_PARTNER_MOTION(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9560",
 "calls": 53,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_KEEP_PARTNER_MOTION",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,bool): FUN_144be0d50 on the motion component allocates the pooled object at +0x1dc0 (the one 0x4526 binds a partner ped to) when true for a non-player, then calls its vfunc +0x38 with the bool; scripts set 1 before pairing two peds and 0 before TASK_FOLLOW_NAV_MESH_TO_COORD."
}
```
