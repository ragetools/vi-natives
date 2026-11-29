---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_PULL_OVER

```c
// 0x644FAD83099BCA80
void _SET_VEHICLE_CAN_PULL_OVER(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92510",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_PULL_OVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9e810: driver AI component 0x30011 (144e24670) +0x14 bit 24 = bool, notify 0x38; callers set 1 beside TASK_VEHICLE_DRIVE_WANDER and drive sequences; bracket SET_VEHICLE_CAN_LEAK_PETROL..SET_VEHICLE_DAMAGE_SCALES"
}
```
