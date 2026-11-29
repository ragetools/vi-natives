---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_PROPELLED_FROM_VEHICLE

```c
// 0x12D28EC456982957
void _SET_PED_PROPELLED_FROM_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA460",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_PROPELLED_FROM_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,bool): FUN_144be02d0 -> ped component slot 0x49 (FUN_14528ee90, also read by 0x4A3A181499F79EF6 _IS_PED_EJECTING low) +0x10 bit 1 = !b; called with 0 beside SET_PED_CAN_RAGDOLL(0) and with 1 after APPLY_PED_DAMAGE_PACK on a ped in a vehicle; bracket SET_PED_PLAYS_HEAD_ON_HORN_ANIM_WHEN_DIES_IN_VEHICLE < x < _SET_PED_RAGDOLL_BONE_SCALE; meaning a guess"
}
```
