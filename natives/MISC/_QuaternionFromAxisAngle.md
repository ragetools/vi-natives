---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_FROM_AXIS_ANGLE

```c
// 0x83BA93D87006F38E
Vector3 _QUATERNION_FROM_AXIS_ANGLE(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D02470",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "144d03660: sin/cos of angle*0.5 (angle=cell2, radians), q.xyz = axis(cells0-1).xyz*sin, q.w = cos (blendps mask 8); axis not normalized"
}
```
