---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_IMMUNITY_FOR_PED

```c
// 0xBB571B3FB0D89FC1
void _SET_DAMAGE_TYPE_IMMUNITY_FOR_PED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6260",
 "calls": 228,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_IMMUNITY_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type, bool): FUN_143ba4430 sets bit 2 of entry[type] (19 entries, stride 0xc, +0xe8) under component FUN_144eda820; SET_PED_MOVE_RATE_OVERRIDE after it is on the suspect list, so the real bracket may be SET_CREATE_RANDOM_COPS..SET_DRIVER_ABILITY, which a SET_DAMAGE_ name fits; that the index is a damage type is still a guess"
}
```
