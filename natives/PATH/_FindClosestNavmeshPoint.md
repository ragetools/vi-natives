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
 "estimate_evidence": "confidence:low: (pos, radius, flags) -> vec3: FUN_144bec9d0 builds a query (flags bit0/bit1 toggle bits of 0x1240380), FUN_14150d210 on DAT_14ab7f678 (122 refs, assumed path server), FUN_14522b9d0(.., pos, out, 0.1, 1.0); scripts pass ped coords plus an offset and use the point; sorts after FIND_ALL_ATTACHED_CARRIABLE_ENTITIES"
}
```
