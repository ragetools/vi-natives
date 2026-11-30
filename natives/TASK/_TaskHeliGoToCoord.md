---
ns: TASK
confidence: rage.tools exe-ghidra-medium
---
## _TASK_HELI_GO_TO_COORD

```c
// 0x7A6DF518FE8F00DA
void _TASK_HELI_GO_TO_COORD(Vehicle heli, Vector3 coords, float heading);
```

## Parameters
* **heli**:
* **coords**:
* **heading**:

## Research
```json
{
 "rva": "0x044C6B40",
 "calls": 17,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "FUN_1444e40e0: builds a vehicle-AI goto task (50.0f at +0xd4) given via FUN_14054f830 (shared with TASK_VEHICLE_DRIVE_WANDER, TASK_HELI_CHASE callees); scripts pass a coord and entity heading on a heli",
 "estimate": "TASK::_TASK_HELI_GO_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, coord, heading) -> FUN_1444e40e0: CVehicle, builds a vehicle-AI task (50.0f at +0xd4, flags 0x820000) given through FUN_14054f830(0x400000); scripts call it on a driverless heli at its own coords and heading after SET_VEHICLE_ENGINE_ON; sorts between TASK_HELI_CHASE and TASK_HELI_MISSION"
}
```
