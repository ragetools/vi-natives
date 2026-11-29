---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _VECTOR_ANGLE

```c
// 0x7C8AC0F560017D7F
float _VECTOR_ANGLE(Vector3 p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04D01EE0",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "144d03c40: acos(clamp(dot(a,b) * rsqrt(|a|^2*|b|^2), -1, 1)) over x,y,z (acos minimax poly, 1.5707963, 3.1415927 for negative), radians; script: acosf(x) - f(a,b)"
}
```
