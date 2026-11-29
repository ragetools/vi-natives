---
ns: VEHICLE
aliases: ["GET_SUITABLE_OBJECT_IN_AREA"]
confidence: rage.tools exe-behaviour+list
---
## GET_RANDOM_VEHICLE_BACK_BUMPER_IN_SPHERE

```c
// 0xCAC92F6C14265773
Entity GET_RANDOM_VEHICLE_BACK_BUMPER_IN_SPHERE(Vector3 p0, float p1, Any p2, int p3, Entity p4);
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
 "rva": "0x04A85930",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 2,
 "evidence": "144aada30 calls the shared sphere search 144aad680(centre, radius, model, flags, mode=2, ignore) that mirrors the GTA V command's BaseGetRandomCarInSphereNoSave: 1453e2820 gathers entities in the sphere, skips the 2-cell ignored vehicle (140d35050), filters by model (1400bf810) and flags (144aad3a0), mode 2 measures from bounding-box min-Y (+0x64, the back); returns a vehicle handle; BACK sorts be"
}
```
