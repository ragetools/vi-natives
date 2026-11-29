---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_LOCATION_IN_AREA_OF_TYPE

```c
// 0x7F9AA9034D23A7FB
BOOL _IS_LOCATION_IN_AREA_OF_TYPE(Vector3 p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C00C0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_IS_LOCATION_IN_AREA_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_141713380(coords, hash): FUN_144ec8b40, manager FUN_1417133c0, FUN_141701e60 turns the position into a key (vfunc +0x40) and finds the hash in buckets +0x120/+0x128; scripts always pass 0x36548962 and then call 0x10117A64433BD4FA(coords, 8, &out); 0x99E3 uses the same entry FUN_144ec8b40"
}
```
