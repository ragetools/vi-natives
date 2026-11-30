---
ns: PATH
confidence: rage.tools estimate low
---
## _FIND_CLOSEST_NAVMESH_POINT

```c
// 0x46B2A15AF2D22DCF
Vector3 _FIND_CLOSEST_NAVMESH_POINT(Vector3 p0, float p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BC9D40",
 "calls": 7,
 "arg_cells": 4,
 "return_cells": 2,
 "estimate": "PATH::_FIND_CLOSEST_NAVMESH_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "query on path server DAT_14ab7f678 (FUN_14150d210 sphere search radius, flags bits toggle 0x1240380), FUN_14522b9d0 returns a point; scripts pass ped coords, 15/80, flags 0/3 and compare with zero vector"
}
```
