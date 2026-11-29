---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _TRANSFORM_MULTIPLY

```c
// 0xD48FDE10275D4C71
Any _TRANSFORM_MULTIPLY(Vector3 p0, Vector3 p1, Vector3 p2, Vector3 p3);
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
 "rva": "0x04D02820",
 "calls": 8,
 "arg_cells": 8,
 "return_cells": 4,
 "evidence": "144d03230: T1=(q1 cells0-1, p1 cells2-3), T2=(q2 cells4-5, p2 cells6-7); out q = q1*q2, out p = p1 + rotate(p2 by q1): T1*T2 (child transform into parent space)"
}
```
