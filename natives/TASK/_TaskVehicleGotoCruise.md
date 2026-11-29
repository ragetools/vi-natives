---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_GOTO_CRUISE

```c
// 0xA6DB2A5168DC59AD
void _TASK_VEHICLE_GOTO_CRUISE(Entity p0, Entity p1, Vector3 p2, unsigned int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C97F0",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_GOTO_CRUISE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, vector, int style) -> FUN_1444d9330 -> FUN_145c3a5d0 with mission type 1 (GTA V MISSION_CRUISE), radii 20.0/4.0; scripts pass driving style 0x00104083; sorts before TASK_VEHICLE_GOTO_NAVMESH"
}
```
