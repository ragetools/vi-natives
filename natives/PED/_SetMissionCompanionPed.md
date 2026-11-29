---
ns: PED
confidence: rage.tools estimate low
---
## _SET_MISSION_COMPANION_PED

```c
// 0x1DE2344762D1AE35
void _SET_MISSION_COMPANION_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90C10",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_MISSION_COMPANION_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): FUN_143e96040 resolves the CPed and writes the bool to byte +0x3b9 of component FUN_140fe83b0(+0x9c); only ufoseeker calls it, beside SET_PED_RELATIONSHIP_GROUP_HASH and injured locomotion; component and word unknown; between SET_MAX_WANTED_LEVEL and SET_MISSION_FLAG"
}
```
