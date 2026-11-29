---
ns: PED
confidence: rage.tools estimate low
---
## _SET_ENABLE_GROUP_FOLLOW

```c
// 0x4E6F915D5756A313
void _SET_ENABLE_GROUP_FOLLOW(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6AB0",
 "calls": 49,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ENABLE_GROUP_FOLLOW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group,bool): group FUN_1459284d0 -> FUN_144152460 loops the member slots (+0x40 step 0xc0) and sets component 0x23 +0x10 bit1 = !b, the per-ped bit 0x5191 sets directly; called with 0 on the player's group; after 0xBF11 in the SET_ENABLE_ bracket; the behaviour the bit gates is a guess"
}
```
