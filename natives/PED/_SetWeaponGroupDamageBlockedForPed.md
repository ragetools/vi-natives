---
ns: PED
confidence: rage.tools estimate low
---
## _SET_WEAPON_GROUP_DAMAGE_BLOCKED_FOR_PED

```c
// 0x5A3D1D7221172CF5
void _SET_WEAPON_GROUP_DAMAGE_BLOCKED_FOR_PED(Entity p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDBD90",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_WEAPON_GROUP_DAMAGE_BLOCKED_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash,bool): FUN_144bdf050 -> ped damage-modifier record (FUN_144bdd5b0, the record _SET_TOTAL_PED_DAMAGE_FROM_AI writes) FUN_143ba4950 finds or inserts the hash in a sorted 16-byte entry array +0xb8/+0xc0 and sets entry bit 0 = b; scripts pass GROUP_LAUNCHER 0x992827F7 with 1 before TASK_COMBAT_HATED_TARGETS and 0 on cleanup; blocked vs allowed is a guess"
}
```
