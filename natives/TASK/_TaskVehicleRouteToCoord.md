---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _TASK_VEHICLE_ROUTE_TO_COORD

```c
// 0xCAB5B4FC7CB24446
void _TASK_VEHICLE_ROUTE_TO_COORD(Entity p0, Entity p1, Vector3 coords, int drivingStyle, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **coords**:
* **drivingStyle**:
* **p4**:

## Research
```json
{
 "rva": "0x044C9E90",
 "calls": 18,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "FUN_1444d7bb0: CVehicle, task ctor FUN_141a80980 then the vehicle-task helpers of 0x6031; scripts pass GET_VEHICLE_PED_IS_USING, a target coord and styles 0x904007/0x20B30 with small ints; noun guessed | blind second reading: _TASK_VEHICLE_PURSUE_COORD"
}
```
