---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_GOTO_COORD_RAM

```c
// 0xD580563EA0D2737B
void _TASK_VEHICLE_GOTO_COORD_RAM(Entity p0, Entity p1, Entity p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C9770",
 "calls": 4,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_GOTO_COORD_RAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, target, int) -> FUN_1444d93b0 -> FUN_145c3a5d0 with mission type 2 (GTA V MISSION_RAM), radii 20.0/4.0; scripts pass the player, a vehicle and a coord; the mission meaning comes from GTA V's enum only"
}
```
