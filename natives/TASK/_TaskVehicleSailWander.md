---
ns: TASK
aliases: ["_TASK_VEHICLE_SCRAM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_VEHICLE_SAIL_WANDER

```c
// 0x8BE4B2446849EF14
void _TASK_VEHICLE_SAIL_WANDER(Ped p0, Vehicle p1, float speed, int drivingFlags, Entity p4, Entity p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **speed**:
* **drivingFlags**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044CA030",
 "calls": 3,
 "arg_cells": 11,
 "return_cells": 0,
 "evidence": "Vehicle class 9-11 task on the sail helper 1453e5f00; every site passes empty entity refs, max speed and then SET_PED_KEEP_TASK after SET_PED/VEHICLE_AS_NO_LONGER_NEEDED, the drive-wander release pattern; entity roles unknown | third blind reading agrees: _TASK_VEHICLE_SAIL_WANDER_ADVANCED"
}
```
