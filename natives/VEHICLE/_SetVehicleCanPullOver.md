---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_PULL_OVER

```c
// 0x644FAD83099BCA80
void _SET_VEHICLE_CAN_PULL_OVER(Vehicle p0, BOOL p1);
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
 "estimate_evidence": "Driver-AI component (index 0x11) flags +0x14 bit 24 = bool with change notify 0x38; set 1 after TASK_VEHICLE_DRIVE_TO_DESTINATION sequences and beside SET_TRANSPORT_CONFIG_FLAG; exact behaviour unknown"
}
```
