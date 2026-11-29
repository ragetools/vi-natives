---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERLIN_NOISE_3D

```c
// 0x527163D2EBCE5901
float _GET_PERLIN_NOISE_3D(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D02420",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "1421556e0 -> 140f56460: improved Perlin gradient noise of v.xyz (floor, fade 6t^5-15t^4+10t^3, permutation table 1461edf60, gradient table 1461ee760, trilinear blend); native returns clamp(noise+0.5, 0, 1); lattice wrap mask = min(TLS[0x7a0]-1, 255), so the period comes from thread state (unexplained); script uses it for wobble amplitudes"
}
```
