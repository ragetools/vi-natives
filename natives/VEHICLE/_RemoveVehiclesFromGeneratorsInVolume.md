---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _REMOVE_VEHICLES_FROM_GENERATORS_IN_VOLUME

```c
// 0xAFF59058E3078CB7
void _REMOVE_VEHICLES_FROM_GENERATORS_IN_VOLUME(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D330",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "VEHICLE::_REMOVE_VEHICLES_FROM_GENERATORS_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int area): script area 144f1f810 -> 1431045f0 walks entities of type flag 0x800 and tests each with the area shape vfunc +0x40; called in cleanup after _SET_ALL_VEHICLE_GENERATORS_DISABLED_FOR_VOLUME(v,0,0) and before _CLEAR_VOLUME_AREA; GTA V REMOVE_VEHICLES_FROM_GENERATORS_IN_AREA analogue; sorts (REMOVE_VEHICLE_WINDOW,REMOVE_WAYPOINT_RECORDING)"
}
```
