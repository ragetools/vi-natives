---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_LERP

```c
// 0x41BD4E31917C5AEF
Vector3 _VECTOR_LERP(float p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04D021D0",
 "calls": 165,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "1455db5d0: a + t*(b-a) on all four lanes, t=cell0, a=cells1-2, b=cells3-4"
}
```
