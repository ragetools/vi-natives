---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_PARKED

```c
// 0x37092468DD860B52
BOOL _GET_IS_VEHICLE_PARKED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83AE0",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_PARKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: component 144eb34d0 +0x10, true when bit 1 is set, else bit 3; scripts use \"IS_POINT_IN_VOLUME || this\" and \"!this && !IS_VEHICLE_STOPPED\"; before GET_IS_WAYPOINT_RECORDING_LOADED"
}
```
