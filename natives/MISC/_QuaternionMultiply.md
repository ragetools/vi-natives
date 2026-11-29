---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_MULTIPLY

```c
// 0xE3C343F66DED7D96
Vector3 _QUATERNION_MULTIPLY(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D02590",
 "calls": 101,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "1455db340: Hamilton product a*b, a=cells0-1, b=cells2-3: x=aw*bx+ax*bw+ay*bz-az*by, y=aw*by-ax*bz+ay*bw+az*bx, z=aw*bz+ax*by-ay*bx+az*bw, w=aw*bw-ax*bx-ay*by-az*bz; script: q = f(q, _QUATERNION_FROM_EULER(v))"
}
```
