---
ns: TASK
confidence: rage.tools exe-ghidra-medium
---
## _TASK_VEHICLE_AUTOPILOT_TO_COORD

```c
// 0xB79C24D385DE0363
void _TASK_VEHICLE_AUTOPILOT_TO_COORD(Vehicle p0, int mission, Vector3 coords, float speed, Hash drivingStyle);
```

## Parameters
* **p0**:
* **mission**:
* **coords**:
* **speed**:
* **drivingStyle**:

## Research
```json
{
 "rva": "0x044C8EC0",
 "calls": 14,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "FUN_1444db290: CVehicle only, no ped; builds vehicle-AI task 0x1e2 (the task 0xBCC9 polls). Scripts call it on a vehicle instead of TASK_VEHICLE_MISSION_COORS_TARGET for its driver, (veh, 4, coord, 28.0, 0x109034); story passes mode 5",
 "estimate": "TASK::_TASK_VEHICLE_AUTOPILOT_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, mode 4/5, coord, float speed, int driving style 0x109034) -> FUN_1444db290: CVehicle only, no ped, vehicle-AI task 0x1e2 through FUN_144fe39f0/FUN_1408a3b20; sorts between _TASK_VEHICLE_ADD_NEXT_DESTINATION and TASK_VEHICLE_CHASE; name guessed"
}
```
