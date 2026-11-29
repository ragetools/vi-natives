---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _TRANSFORM_POINT

```c
// 0x16DA34BADFD445EB
Vector3 _TRANSFORM_POINT(Vector3 p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04D028C0",
 "calls": 9,
 "arg_cells": 6,
 "return_cells": 2,
 "evidence": "144d031d0: out = rotate(v by q) + p with q=cells0-1, p=cells2-3, v=cells4-5 (t=2(q.xyz x v); v + w*t + q.xyz x t); call sites pass a Cells4 bone transform (quat,pos) and a local position"
}
```
