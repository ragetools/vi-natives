---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _QUATERNION_TO_EULER_YXZ

```c
// 0x75D7EF05B2C9D30B
Vector3 _QUATERNION_TO_EULER_YXZ(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D025F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(quaternion) -> Vector3: helper 144d033c0 scales q by sqrt(2), forms rotation-matrix terms, then rsqrt/asin/atan2 with a gimbal clamp 0.99999 (0x3f7fffef); the handler sits between _QUATERNION_MULTIPLY and _QUATERNION_TO_EULER (which has its own code), its helper next to _QUATERNION_FROM_EULER_YXZ's (144d039f0); the one call converts _QUATERNION_MULTIPLY(_QUATERNION_FROM_EULER_YXZ(...), q) back, s"
}
```
