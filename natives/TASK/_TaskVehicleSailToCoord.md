---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_SAIL_TO_COORD

```c
// 0xB885A724498124A9
void _TASK_VEHICLE_SAIL_TO_COORD(Entity p0, Entity p1, Vector3 p2, float p3, int p4, float p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044C9F90",
 "calls": 2,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "(ped, vehicle, coord, speed, flags 0x800000, 15.0, int 4) -> 1444d7470: CVehicle, checks existing task 0x21f (1408a3b20), ctor 144a01820, given to driver (141854450/141b7e490); both call sites are cases 0/1 of the boat-only switch (func_10525F, beside TASK_BOAT_MISSION cases 2/4) with a destination coord"
}
```
