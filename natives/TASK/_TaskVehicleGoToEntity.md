---
ns: TASK
aliases: ["_TASK_VEHICLE_GOTO_ENTITY"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_VEHICLE_GO_TO_ENTITY

```c
// 0x6031E80E0CB40FCC
void _TASK_VEHICLE_GO_TO_ENTITY(Entity p0, Entity p1, Entity target, float speed, Hash drivingStyle, float distance);
```

## Parameters
* **p0**:
* **p1**:
* **target**:
* **speed**:
* **drivingStyle**:
* **distance**:

## Research
```json
{
 "rva": "0x044C9660",
 "calls": 14,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "FUN_1444d94e0: (ped, vehicle, target, speed, style, distance) is GTA V TASK_VEHICLE_FOLLOW's shape and shares its engine path; scripts drive to the player ped (15.0, 0x904117, 6.0) when he is on foot, and use 0x8D23 when he is in a vehicle",
 "estimate": "TASK::_TASK_VEHICLE_GOTO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, target ped, float speed, int driving style, float distance) is GTA V TASK_VEHICLE_FOLLOW's signature -> FUN_1444d94e0 (task ctor FUN_141854450); TASK_VEHICLE_FOLLOW is held by 0xF9D91C49 just before; sorts before TASK_VEHICLE_GOTO_NAVMESH"
}
```
