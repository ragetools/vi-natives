---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_AREA_FOR_PED

```c
// 0x45E5B9B501DFA9A8
void _ADD_AREA_FOR_PED(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CCD530",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_ADD_AREA_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, struct): 143ceb0d0 gets the ped component (1407ba8d0, ECS kind 6) and 1439a6a10 appends a 0x30-byte record {vec, vec, radius +0x20, min z +0x24, max z +0x28, flags +0x2c & 7} to its list +0x50 (max 32, count +0x650); scripts add script-area shaped cylinders to _GET_PARTNER_PED; purpose of the list (restrict or avoid) not traced; first handler of the camera/clock run, before 0"
}
```
