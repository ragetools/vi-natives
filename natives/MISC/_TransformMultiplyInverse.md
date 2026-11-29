---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _TRANSFORM_MULTIPLY_INVERSE

```c
// 0xC6DF776D9053B4A3
Any _TRANSFORM_MULTIPLY_INVERSE(Vector3 p0, Vector3 p1, Vector3 p2, Vector3 p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value
Returns 4 cells.

## Research
```json
{
 "rva": "0x04D02930",
 "calls": 17,
 "arg_cells": 8,
 "return_cells": 4,
 "evidence": "144d030f0: T1=(q1 cells0-1, p1 cells2-3), T2=(q2 cells4-5, p2 cells6-7); out q = conjugate(q1)*q2, out p = rotate(p2-p1 by conjugate(q1)): inverse(T1)*T2, T2 expressed relative to T1"
}
```
