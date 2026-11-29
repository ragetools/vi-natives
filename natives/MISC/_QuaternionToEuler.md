---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_TO_EULER

```c
// 0xB228F1A9A107367F
Vector3 _QUATERNION_TO_EULER(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D02650",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "1455db0d0: q scaled by sqrt2 (1.4142135); x=atan2(2(wx+yz), 1-2(x^2+y^2)), y=atan2(2(wy-xz), sqrt(1-sinp^2)), z=atan2(2(wz+xy), 1-2(y^2+z^2)); gimbal |sinp|>0.999999 -> x=2*atan2(x,w), z=0 (multiplier 14615be60 = 2,1,0); radians, inverse of _QUATERNION_FROM_EULER"
}
```
