---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_LOOK_AT

```c
// 0x61E0D6465AD78AFB
Entity _QUATERNION_LOOK_AT(Entity p0, Entity p1, int p2, int p3, Entity p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04D02240",
 "calls": 65,
 "arg_cells": 8,
 "return_cells": 2,
 "evidence": "142155720 -> 14540e410: q1 = shortest arc taking axis[cell4] to normalize(target cells0-1 - eye cells2-3), then twist q2 about that direction so axis[cell5] (rotated by q1) meets normalize(upPoint cells6-7 - eye) projected on the plane, result q2*q1; axis table 146727b70 = +X,+Y,+Z,-X,-Y,-Z; script: SetObjectRot(bone, f(GetObjectPos(target), GetObjectPos(bone), 0, 2, GetObjectPos(pole)))"
}
```
