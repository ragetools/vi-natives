---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_FROM_EULER

```c
// 0x5E0BCBEB228DF00B
Vector3 _QUATERNION_FROM_EULER(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D02110",
 "calls": 194,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "144d03840: per-lane sin/cos of v*0.5 (range reduction by 1/pi=0.31830987, minimax polys), q.x=sx*cy*cz-cx*sy*sz, q.y=cx*sy*cz+sx*cy*sz, q.z=cx*cy*sz-sx*sy*cz, q.w=cx*cy*cz+sx*sy*sz = qz*qy*qx; angles in radians (no degree factor); inverse of _QUATERNION_TO_EULER"
}
```
