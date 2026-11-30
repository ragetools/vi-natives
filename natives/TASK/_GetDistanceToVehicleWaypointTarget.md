---
ns: TASK
aliases: ["_GET_DISTANCE_ALONG_VEHICLE_RECORDING"]
confidence: rage.tools estimate low
---
## _GET_DISTANCE_TO_VEHICLE_WAYPOINT_TARGET

```c
// 0x3FCAEFF921DFB6A6
float _GET_DISTANCE_TO_VEHICLE_WAYPOINT_TARGET(Vehicle p0);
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
 "estimate": "TASK::_GET_DISTANCE_TO_VEHICLE_WAYPOINT_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "Driver component with flag +0x7C0 bit 1 gives the waypoint object (helper shared with GET_VEHICLE_WAYPOINT_TARGET_POINT); returns its float +0x1604, -1.0 when none. Scripts compare it with 8 and 70 and square it beside entity coords."
}
```
