---
ns: PED
confidence: rage.tools estimate low
---
## _REMOVE_COMPANION_FROM_PED

```c
// 0xF3043095112DFF9F
void _REMOVE_COMPANION_FROM_PED(Entity p0, Entity p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD3DE0",
 "calls": 100,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_COMPANION_FROM_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, ped, bool, bool): FUN_144be5a90 needs one ped flagged as player (FUN_144e238f0 bit 2), FUN_1439a7210 detaches the other from that ped's 0x2000e group (role +0x684), FUN_142db39b0 drops components 0x2000e/0x20010/0x20023; undo of 0xC753288C9B024633; fits after _RELEASE_PERSCHAR_OWNERSHIP and before REMOVE_GROUP but breaks _REMOVE_PED_EMOTIONAL_PRESET (suspect list); COMPANION "
}
```
