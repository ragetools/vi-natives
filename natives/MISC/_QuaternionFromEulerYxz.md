---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_FROM_EULER_YXZ

```c
// 0x81850B13F1D13E85
Vector3 _QUATERNION_FROM_EULER_YXZ(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D020B0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "144d039f0: per-lane sin/cos of v*0.5 (same 1/pi range reduction and minimax polys as _QUATERNION_FROM_EULER 0x5E0BCBEB228DF00B, handler right after it), q.x=sx*cy*cz-cx*sy*sz, q.y=cx*sy*cz+sx*cy*sz, q.z=cx*cy*sz+sx*sy*cz, q.w=cx*cy*cz-sx*sy*sz = qz*qx*qy (checked numerically against all six orders); neighbour is qz*qy*qx (RAGE XYZ: X applied first), so this one applies Y, then X, then Z = YXZ, GTA"
}
```
