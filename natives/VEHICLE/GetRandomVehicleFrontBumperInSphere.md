---
ns: VEHICLE
aliases: ["GET_SUITABLE_PED_IN_AREA"]
confidence: rage.tools exe-behaviour+list
---
## GET_RANDOM_VEHICLE_FRONT_BUMPER_IN_SPHERE

```c
// 0x067936C0C47A72C9
Entity GET_RANDOM_VEHICLE_FRONT_BUMPER_IN_SPHERE(Vector3 p0, float p1, Any p2, int p3, Entity p4);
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
 "rva": "0x04A859C0",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 2,
 "evidence": "144aad9e0 is the same wrapper of 144aad680 as 0xCAC9 but mode=1, measuring from bounding-box max-Y (+0x74, the front); (centre, radius, model, flags, vehicle to ignore) -> vehicle, exactly the GTA V command's arguments and its FRONT_BUMPER_CHECK base call"
}
```
