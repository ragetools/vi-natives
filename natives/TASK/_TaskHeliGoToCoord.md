---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_HELI_GO_TO_COORD

```c
// 0x7A6DF518FE8F00DA
void _TASK_HELI_GO_TO_COORD(Entity p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C6B40",
 "calls": 17,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_TASK_HELI_GO_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, coord, heading) -> FUN_1444e40e0: CVehicle, builds a vehicle-AI task (50.0f at +0xd4, flags 0x820000) given through FUN_14054f830(0x400000); scripts call it on a driverless heli at its own coords and heading after SET_VEHICLE_ENGINE_ON; sorts between TASK_HELI_CHASE and TASK_HELI_MISSION"
}
```
