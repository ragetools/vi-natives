---
ns: TASK
aliases: ["_TASK_VEHICLE_GOTO_COORD_RAM"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_VEHICLE_GO_TO_POINT_FAST

```c
// 0xD580563EA0D2737B
void _TASK_VEHICLE_GO_TO_POINT_FAST(Entity p0, Entity p1, Vector3 coords, int drivingStyle);
```

## Parameters
* **p0**:
* **p1**:
* **coords**:
* **drivingStyle**:

## Research
```json
{
 "rva": "0x044C9770",
 "calls": 4,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "FUN_1444d93b0 -> DRIVE_TO_DESTINATION builder with speed 60.0 fixed, style|0x4000, mode 2, radii 20/4; scripts send the player's/racer's vehicle to a tagged node position (street racer outro). modpapi types arg 3 as Entity; it is the destination",
 "estimate": "TASK::_TASK_VEHICLE_GOTO_COORD_RAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, target, int) -> FUN_1444d93b0 -> FUN_145c3a5d0 with mission type 2 (GTA V MISSION_RAM), radii 20.0/4.0; scripts pass the player, a vehicle and a coord; the mission meaning comes from GTA V's enum only"
}
```
