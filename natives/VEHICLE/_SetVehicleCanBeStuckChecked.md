---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_BE_STUCK_CHECKED

```c
// 0x59D3075D3CDA5945
void _SET_VEHICLE_CAN_BE_STUCK_CHECKED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92150",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_BE_STUCK_CHECKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9ed00: component 1400f7490 +0x10 bit 26 = bool (the component whose +0x20..+0x26 0xBF12 writes); introairboat calls (veh,0)/(veh,1) around knock-out checks; sorts in SET_VEHICLE_BURNOUT..SET_VEHICLE_CAN_BE_TARGETTED; meaning guessed from the shared component only",
 "scripthook_vi_guess": "SET_VEHICLE_BURNOUT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
