---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_INVERSE_ROTATE_VECTOR

```c
// 0xC8A929793818F6BF
Vector3 _QUATERNION_INVERSE_ROTATE_VECTOR(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D02710",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 2,
 "evidence": "1455db000: v rotated by conjugate(q) (xyz negated, blend mask 8), t=2(q' x v), v + w*t + q' x t; q=cells0-1, v=cells2-3"
}
```
