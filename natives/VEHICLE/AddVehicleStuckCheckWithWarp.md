---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-signature-differs
---
## ADD_VEHICLE_STUCK_CHECK_WITH_WARP

```c
// 0xF68C07BB40B1A8E9
void ADD_VEHICLE_STUCK_CHECK_WITH_WARP(Vehicle p0, float p1, int p2, BOOL p3, BOOL p4, BOOL p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x04A7E600",
 "calls": 45,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "GTA V name, not taken, 7 params = 8 cells (vehicle CVehicle, float, int, bool, bool, bool, int) -> FUN_144abdca0: when the last arg is non-zero FUN_1429e26a0 fills the first free of 16 slots DAT_14a4a7ed0.. (stride 0x40) with the vehicle and its position; 0x3A60 fills the 6-slot list beside it through the same FUN_141fbba70(veh, 2); sorts after _ADD_VEHICLE_DRIVING_SETTINGS_TO_VOLUME and before AD"
}
```
