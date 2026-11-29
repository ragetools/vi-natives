---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_NORMALIZE

```c
// 0x25FF7C675A285834
Vector3 _VECTOR_NORMALIZE(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D023C0",
 "calls": 91,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "1455db580: length from x,y,z only (blendps mask 8 zeroes w, hadd x2), rsqrt + one Newton step, all four lanes scaled; no zero-length guard"
}
```
