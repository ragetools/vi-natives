---
ns: PED
aliases: ["SET_PED_UPPER_BODY_DAMAGE_ONLY", "_SET_PED_TREAT_AS_CLIMBABLE"]
confidence: rage.tools estimate low
---
## _SET_PED_USE_KINEMATIC_PHYSICS

```c
// 0xAA6EFD3E734DAAC3
void _SET_PED_USE_KINEMATIC_PHYSICS(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA8E0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_USE_KINEMATIC_PHYSICS",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes toggle to +0x58c of ped component 0x38 (shared with SET_PED_CAN_RAGDOLL, IS_PED_RAGDOLL). One call sets 1 next to SET_PED_CAN_RAGDOLL(false); official name in window, (Ped, BOOL) fits, modpapi suggests it.",
 "scripthook_vi_guess": "SET_PED_UPPER_BODY_DAMAGE_ONLY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
