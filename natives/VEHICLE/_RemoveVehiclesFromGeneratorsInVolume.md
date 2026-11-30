---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_VEHICLES_FROM_GENERATORS_IN_VOLUME

```c
// 0xAFF59058E3078CB7
void _REMOVE_VEHICLES_FROM_GENERATORS_IN_VOLUME(int area);
```

## Parameters
* **area**:

## Research
```json
{
 "rva": "0x04A8D330",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(area) resolves the script area (144f1f810) and walks vehicle-type entities testing each against the area shape; called right after _SET_ALL_VEHICLE_GENERATORS_ACTIVE_IN_VOLUME/_DISABLED and area clears; GTA V REMOVE_VEHICLES_FROM_GENERATORS_IN_AREA analogue",
 "estimate": "VEHICLE::_REMOVE_VEHICLES_FROM_GENERATORS_IN_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int area): script area 144f1f810 -> 1431045f0 walks entities of type flag 0x800 and tests each with the area shape vfunc +0x40; called in cleanup after _SET_ALL_VEHICLE_GENERATORS_DISABLED_FOR_VOLUME(v,0,0) and before _CLEAR_VOLUME_AREA; GTA V REMOVE_VEHICLES_FROM_GENERATORS_IN_AREA analogue; sorts (REMOVE_VEHICLE_WINDOW,REMOVE_WAYPOINT_RECORDING)"
}
```
