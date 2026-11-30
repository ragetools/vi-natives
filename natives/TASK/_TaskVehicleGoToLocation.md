---
ns: TASK
aliases: ["_TASK_VEHICLE_GO_TO_COORD"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_VEHICLE_GO_TO_LOCATION

```c
// 0xFC3DA909062674AE
void _TASK_VEHICLE_GO_TO_LOCATION(Entity p0, Entity p1, Vector3 coords, float speed, int drivingStyle);
```

## Parameters
* **p0**:
* **p1**:
* **coords**:
* **speed**:
* **drivingStyle**:

## Research
```json
{
 "rva": "0x044C96F0",
 "calls": 3,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "FUN_1444d9430 -> the TASK_VEHICLE_DRIVE_TO_DESTINATION builder with mode 4, radii 20/4, then sets flag 8 on the drive task 0x1ce; scripts pass the ped, GET_VEHICLE_PED_IS_USING, a fixed coord and 24-30.0",
 "estimate": "TASK::_TASK_VEHICLE_GO_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, vector, float speed, int flags) -> FUN_1444d9430 -> FUN_145c3a5d0 with mission type 4 (GTA V MISSION_GOTO), radii 20.0/4.0, script task 0xcd; scripts pass 24.0/30.0 and 128/0; sorts after TASK_VEHICLE_FOLLOW, before 0xD580"
}
```
