---
ns: VEHICLE
aliases: ["_REGISTER_VEHICLE_IN_LOCK_VOLUME"]
confidence: rage.tools estimate low
---
## _REGISTER_VEHICLE_AI_FLAG

```c
// 0x399E0CA5841E1407
void _REGISTER_VEHICLE_AI_FLAG(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CAF0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_REGISTER_VEHICLE_AI_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle AI component (shared with TASK_HELI_CHASE) +0x10 bit 16 = bool; scripts set 1/0 on a mission vehicle around volume-lock and transport-config setup; meaning guessed."
}
```
