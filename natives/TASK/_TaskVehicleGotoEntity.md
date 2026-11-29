---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_GOTO_ENTITY

```c
// 0x6031E80E0CB40FCC
void _TASK_VEHICLE_GOTO_ENTITY(Entity p0, Entity p1, Entity p2, float p3, unsigned int p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044C9660",
 "calls": 14,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_GOTO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, target ped, float speed, int driving style, float distance) is GTA V TASK_VEHICLE_FOLLOW's signature -> FUN_1444d94e0 (task ctor FUN_141854450); TASK_VEHICLE_FOLLOW is held by 0xF9D91C49 just before; sorts before TASK_VEHICLE_GOTO_NAVMESH"
}
```
