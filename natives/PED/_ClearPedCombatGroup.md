---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_COMBAT_GROUP

```c
// 0x879D40B162C2AFA6
void _CLEAR_PED_COMBAT_GROUP(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE370",
 "calls": 76,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_COMBAT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped): CPed (0x94821659), component FUN_14526f780(+0x9C), FUN_141511b60(comp, 0, 0xC) -> FUN_141511c00 on comp+0x1BE0 detaches the ped from its current group object (member counts +0x30/+0x34 against caps +0x158/+0x168, reason code 0xC); the same slot is set to a hash-named object (map 0x149e40c58, lookup FUN_140a0f4b0) by 0x8CC3E571D2F493D1 (ped, hash) in SET_PED_COMBAT_BEHAVIOUR."
}
```
