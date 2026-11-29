---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_CROSS

```c
// 0x06F98A13115019C0
Vector3 _VECTOR_CROSS(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D01F90",
 "calls": 76,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "144d03ba0: a.yzx*b.zxy - a.zxy*b.yzx (shufps 0xc9/0xd2), a=cells0-1, b=cells2-3: a x b; script normalizes the result (_VECTOR_NORMALIZE(_VECTOR_CROSS(...)))"
}
```
