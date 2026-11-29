---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_ROTATE_VECTOR

```c
// 0xEF69383F9A5F5FEC
Vector3 _QUATERNION_ROTATE_VECTOR(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D026B0",
 "calls": 80,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "1455db070: t=2(q.xyz x v), out = v + q.w*t + q.xyz x t; q=cells0-1, v=cells2-3; script rotates (1,0,0) by a quaternion to get an axis"
}
```
