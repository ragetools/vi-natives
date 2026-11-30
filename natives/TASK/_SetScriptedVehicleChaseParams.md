---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_SCRIPTED_VEHICLE_CHASE_PARAMS

```c
// 0xA012FE5FF833DC7F
void _SET_SCRIPTED_VEHICLE_CHASE_PARAMS(Vehicle p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C3C40",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCRIPTED_VEHICLE_CHASE_PARAMS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444ed8d0: finds vehicle task 0x1f1 and stores int and float; one call passes 2500 and 30.0 right after SET_TASK_VEHICLE_CHASE_IDEAL_PURSUIT_DISTANCE"
}
```
