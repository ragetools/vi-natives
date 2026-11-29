---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_AUTOPILOT_TO_COORD

```c
// 0xB79C24D385DE0363
void _TASK_VEHICLE_AUTOPILOT_TO_COORD(Entity p0, int p1, Vector3 p2, float p3, unsigned int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C8EC0",
 "calls": 14,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_AUTOPILOT_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, mode 4/5, coord, float speed, int driving style 0x109034) -> FUN_1444db290: CVehicle only, no ped, vehicle-AI task 0x1e2 through FUN_144fe39f0/FUN_1408a3b20; sorts between _TASK_VEHICLE_ADD_NEXT_DESTINATION and TASK_VEHICLE_CHASE; name guessed"
}
```
