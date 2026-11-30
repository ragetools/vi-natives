---
ns: VEHICLE
aliases: ["_SET_VEHICLE_TOWING_OFFSET"]
confidence: rage.tools exe-behaviour+list-medium
---
## SET_VEHICLE_TURNS_TO_FACE_COORD

```c
// 0xB355AA74DF65D1B5
void SET_VEHICLE_TURNS_TO_FACE_COORD(Vehicle p0, Any p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A94B50",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "4 cells (vehicle, 2 values) and the handler only resolves the vehicle (143c29630) and drops both values: the GTA V command (vehicle, PointAtX, PointAtY) computes a heading it never stores, so it compiles to the same no-op; the one call (hightechfishing) passes x and y of GET_ENTITY_COORDS(entity)+offset; sole candidate, sorts TOW_TRUCK_ARM_POSITION < TURNS_TO_FACE_COORD < TURRET_SPEED_THIS_FRAME"
}
```
