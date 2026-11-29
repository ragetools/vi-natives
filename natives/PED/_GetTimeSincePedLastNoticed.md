---
ns: PED
confidence: rage.tools estimate low
---
## _GET_TIME_SINCE_PED_LAST_NOTICED

```c
// 0x722A762503ED00B8
unsigned int _GET_TIME_SINCE_PED_LAST_NOTICED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCEAC0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_TIME_SINCE_PED_LAST_NOTICED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool slot) -> ped intelligence (FUN_144f013e0 -> FUN_144f01450) +0x1298 + slot*4 timestamp, FUN_144dc06d0(stamp, DAT_14abbef40 the frame time) = elapsed; called with 0 next to _IS_PED_RESPONDING_TO_ANY_EVENT and _IS_PED_INVESTIGATING; what is timed is a guess"
}
```
