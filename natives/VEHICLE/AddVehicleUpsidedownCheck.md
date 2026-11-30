---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## ADD_VEHICLE_UPSIDEDOWN_CHECK

```c
// 0x3A60943E38F056FC
void ADD_VEHICLE_UPSIDEDOWN_CHECK(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7E760",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "GTA V name, not taken, (vehicle) = 2 cells: FUN_144abdb60 -> FUN_1429e2540 stores the vehicle in the first free of six slots DAT_14a4a7a20..0x48 (counter reset to 0), the companion of the 16-slot stuck-check list that ADD_VEHICLE_STUCK_CHECK_WITH_WARP (0xF68C) fills through the same FUN_141fbba70(veh, 2); bracket STUCK_CHECK_WITH_WARP < it < ARE_ALL_VEHICLE_WINDOWS_INTACT"
}
```
