---
ns: VEHICLE
aliases: ["_SET_CAN_VEHICLE_GET_DIRTY"]
confidence: rage.tools exe-behaviour+list-medium
---
## SET_CAN_RESPRAY_VEHICLE

```c
// 0x83EC5DAEB55542D8
void SET_CAN_RESPRAY_VEHICLE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E980",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144aa35f0: vehicle (140d35050) component 0x16 (144ec8c40, the visual component that REQUEST_VEHICLE_HIGH_DETAIL_MODEL bit 7, SET_VEHICLE_LOD_MULTIPLIER +0x1c, GET_VEHICLE_DIRT_LEVEL and _SET_VEHICLE_WET_LEVEL use) +0x10 bit 8 = !bool, the inverted store of the GTA V command (bShouldNotChangeColour = !flag); scripts set 0 while setting up mission/heist vehicles beside SET_VEHICLE_IS_STOLEN(0) and S"
}
```
