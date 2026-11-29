---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_INCAPACITATED

```c
// 0x07C52E35B40B2BFB
void _SET_PED_INCAPACITATED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD91E0",
 "calls": 334,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_INCAPACITATED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type, bool): FUN_144be0f90 reads entry type of the set at component 0x15 +0x20 -> +0x68 (FUN_142b80ff0) and, when it differs, adds the entry (definition lookup FUN_14088c150 over 0x28-byte records) or removes it (FUN_142b80930), refused for a player when type is 0; the set-of-types reading is new but the noun is still a guess"
}
```
