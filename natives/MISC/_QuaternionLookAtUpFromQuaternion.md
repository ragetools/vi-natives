---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_LOOK_AT_UP_FROM_QUATERNION

```c
// 0x7640533B8ABF1655
Vector3 _QUATERNION_LOOK_AT_UP_FROM_QUATERNION(Entity p0, Vector3 p1, Entity p2, int p3, int p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x04D022C0",
 "calls": 180,
 "arg_cells": 9,
 "return_cells": 2,
 "evidence": "14540e340: up = rotate(axis[cell7] by q cells2-3), then the same look-at as _QUATERNION_LOOK_AT (14540e410) with target cells0-1, eye cells4-5, forward axis cell6, up axis cell8; script: SetObjectRot(bone, f(GetObjectPos(target), identity quat, GetObjectPos(bone), 3, 1, 1))"
}
```
