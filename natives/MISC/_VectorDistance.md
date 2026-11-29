---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_DISTANCE

```c
// 0x4449261FC4102397
float _VECTOR_DISTANCE(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D01FF0",
 "calls": 87,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "1455db640: sqrt(sum of (a-b)^2 over x,y,z) (blend mask 8 drops w, rsqrtss + Newton, 0 below FLT_MIN): GTA V VDIST with the two points packed as vectors (cells0-1, cells2-3)"
}
```
