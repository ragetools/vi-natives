---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_DRIVER_AI_STATE

```c
// 0xF695BB46F6B5FD33
void _SET_DRIVER_AI_STATE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C120",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_DRIVER_AI_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int < 33) -> driver AI component 0x30011 (141155000 gets or adds it) +0xcc8 state machine 1408a3bd0(sm, state, 0) (no-op when +0x1b0 already equals it); values 0/3/4/14/16 around TASK_VEHICLE_DRIVE_WANDER and STOP_BRINGING_VEHICLE_TO_HALT; state names unknown"
}
```
