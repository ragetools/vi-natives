---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _TRANSFORM_POINT_INVERSE

```c
// 0x74B68D0A64C21EB3
Vector3 _TRANSFORM_POINT_INVERSE(Vector3 p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04D029D0",
 "calls": 22,
 "arg_cells": 6,
 "return_cells": 2,
 "evidence": "144d03080: out = rotate(w - p by conjugate(q)) with q=cells0-1 (xyz negated, blend mask 8), p=cells2-3, w=cells4-5: world point into the local space of (q,p); inverse of _TRANSFORM_POINT"
}
```
