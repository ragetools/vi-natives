---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_SLERP_NEAR

```c
// 0x94B7B94C14707DBF
Vector3 _QUATERNION_SLERP_NEAR(float p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04D02B50",
 "calls": 9,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "144d02bc0: d = 4-lane dot(q1 cells1-2, q2 cells3-4), theta from |d| via atan2-style poly, weights sin((1-t)theta)/sin(theta) and sin(t*theta)/sin(theta), second weight negated when d<0 (shortest path), result normalized, q1 returned when sin(theta)=0; t=cell0; same as GTA V SLERP_NEAR_QUATERNION"
}
```
