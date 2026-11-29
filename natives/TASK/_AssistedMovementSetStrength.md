---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _ASSISTED_MOVEMENT_SET_STRENGTH

```c
// 0x0BA06E2224DE73DF
BOOL _ASSISTED_MOVEMENT_SET_STRENGTH(float p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FCAF0",
 "calls": 35,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(float a, float b) -> bool: same local-player assisted-movement controller as 0x6E60, each value clamped to [0,max] and stored at +0x11B0/+0x11B4 (FUN_142784320), returns whether the controller exists; called with 0.2/0.5/1.0 right after USE_WAYPOINT_RECORDING_AS_ASSISTED_MOVEMENT_ROUTE and (0,0) to release"
}
```
