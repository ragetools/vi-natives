---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_TASK_DATA_VALUE

```c
// 0x63A9D53D4780C66D
int _GET_PED_TASK_DATA_VALUE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85300",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_TASK_DATA_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> int: 144313540(ped, 0, 0, 1) finds or creates a record (1443135f0, manager DAT_149dc62c0) and returns its +0x10; meaning open; before GET_PED_WAYPOINT_PROGRESS"
}
```
