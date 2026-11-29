---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_PASSENGER_TO_COORD

```c
// 0x02E327438D4413F4
void _TASK_VEHICLE_PASSENGER_TO_COORD(Entity p0, Entity p1, Entity p2, Vector3 p3, float p4, int p5, int p6, BOOL p7, BOOL p8, Vector3 p9);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:

## Research
```json
{
 "rva": "0x044C9CA0",
 "calls": 5,
 "arg_cells": 15,
 "return_cells": 0,
 "estimate": "TASK::_TASK_VEHICLE_PASSENGER_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, vehicle, target ped, coord, speed, drivingFlags, int, bool, bool, coord) -> 1444d84e0: vehicle-mission builder 1444d8230 (shared with TASK_VEHICLE_MISSION*) with mission 0x2c fixed, then task 0x1dd fields +0x280 coord, +0x2f0 int, +0x320 bit1; every script passes as target a ped sitting in the same vehicle (SET_PED_INTO_VEHICLE seat 2, perschar IS_PED_IN_VEHICLE, PLAYER_PED_I"
}
```
