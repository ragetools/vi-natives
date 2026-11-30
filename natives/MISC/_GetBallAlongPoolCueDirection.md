---
ns: MISC
aliases: ["_GET_BALL_CLOSEST_TO_POINT_ON_POOL_TABLE"]
confidence: rage.tools estimate low
---
## _GET_BALL_ALONG_POOL_CUE_DIRECTION

```c
// 0x6C2973E1EC132C3D
int _GET_BALL_ALONG_POOL_CUE_DIRECTION(int p0, float p1, float p2, float p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03E84CD0",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_GET_BALL_ALONG_POOL_CUE_DIRECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Pool-table manager (shared with _SET_POOL_BALL_POSITION) with table transform; script passes the cue heading in degrees, cue model length*1.2, radius 0.025 and &dist, accepting index != -1 with dist < 0.2."
}
```
