---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_DOT

```c
// 0xABF30063C8C9F685
float _VECTOR_DOT(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D02050",
 "calls": 61,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "1455db620: a*b, blendps mask 8 zeroes w, two hadds: x,y,z dot product; script: dot of two _VECTOR_NORMALIZE results"
}
```
