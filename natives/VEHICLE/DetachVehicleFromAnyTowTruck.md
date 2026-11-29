---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## DETACH_VEHICLE_FROM_ANY_TOW_TRUCK

```c
// 0x2A6CF278FD7300BD
int DETACH_VEHICLE_FROM_ANY_TOW_TRUCK(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A80750",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> constant 0: a stub that writes 0 and ignores its argument; its one call site (clubvideo) calls it right after IS_VEHICLE_ATTACHED_TO_TOW_TRUCK(towtruck, veh) returns true; GTA V (Vehicle) -> BOOL fits the cells; sorts after 0xC6FD and before DETACH_VEHICLE_FROM_TOW_TRUCK, where the only other list name, DETACH_VEHICLE_FROM_CARGOBOB, takes 4 cells"
}
```
