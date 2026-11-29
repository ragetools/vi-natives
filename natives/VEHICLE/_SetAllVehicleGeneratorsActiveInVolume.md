---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_VOLUME

```c
// 0x72BB4D8B509D51E6
void _SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_VOLUME(int p0, BOOL p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A8DE90",
 "calls": 159,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(handle, bool, unused, bool) -> FUN_144f1f810 resolves the handle in the volume map DAT_14ab5d230 (objects with AABB and typed children, same map as other volume natives) and queues vehicle-generator message type 3 (FUN_1417e2f80 -> FUN_143103790) with the two bools; SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_AREA (previous handler) feeds the same 0x143103xxx queue with a box; sorts between ..._ACTIVE_I"
}
```
