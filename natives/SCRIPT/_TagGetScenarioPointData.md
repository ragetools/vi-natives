---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_SCENARIO_POINT_DATA

```c
// 0x03E9775F2B4218A4
BOOL _TAG_GET_SCENARIO_POINT_DATA(unsigned int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467790",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope, &out) -> 144472a80 -> 142a01640(mgr, tag, scope, 0) (scope list +0x1d8/+0x1e0) copies a 48-byte record; directly before shipped _TAG_GET_SCENARIO_POINT; callers TASK_START_SCENARIO_AT_POSITION with its position"
}
```
