---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_TRAFFIC_AVOIDANCE

```c
// 0x2028E822EB5D2B44
void _DISABLE_VEHICLE_TRAFFIC_AVOIDANCE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80AB0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_TRAFFIC_AVOIDANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "Toggles bit 28 of +0x10 of the driver-AI component (144e24670) with change event 0x1c; scripts set it with SET_VEHICLE_IS_RACING on chase vehicles and toggle it by whether the vehicle is inside a volume."
}
```
