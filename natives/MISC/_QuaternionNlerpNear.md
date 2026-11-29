---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_NLERP_NEAR

```c
// 0xAE4D2A87E110B846
Vector3 _QUATERNION_NLERP_NEAR(float p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04D02350",
 "calls": 14,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "144d037c0: q2 negated when 4-lane dot(q1,q2)<0, lerp q1 + t*(q2-q1), then 4-lane normalize; t=cell0, q1=cells1-2, q2=cells3-4"
}
```
