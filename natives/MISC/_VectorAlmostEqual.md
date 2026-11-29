---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_ALMOST_EQUAL

```c
// 0x1D0555307B605F8A
BOOL _VECTOR_ALMOST_EQUAL(Vector3 p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04D02170",
 "calls": 10,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "1455db5f0: (a-tol <= b) & (b <= a+tol) per lane, movmskps & 7 == 7 so x,y,z only, per-component not Euclidean; a=cells0-1, b=cells2-3, tol=cell4 (script passes 1e-5, 1e-3); returns bool"
}
```
