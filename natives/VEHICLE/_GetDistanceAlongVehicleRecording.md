---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_DISTANCE_ALONG_VEHICLE_RECORDING

```c
// 0x3FCAEFF921DFB6A6
float _GET_DISTANCE_ALONG_VEHICLE_RECORDING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82E00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_DISTANCE_ALONG_VEHICLE_RECORDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> float: 14522be80 = driver component 144e24640, when flag +0x7C0 bit 1 its mission object +0x780, returns +0x1604, -1.0 when none; callers sit with GET_SCRIPT_TASK_STATUS and REMOVE_WAYPOINT_RECORDING; between GET_DISPLAY_NAME_FROM_VEHICLE_MODEL and GET_DRIVER_OF_VEHICLE"
}
```
