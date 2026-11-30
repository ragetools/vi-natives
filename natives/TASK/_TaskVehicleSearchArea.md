---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _TASK_VEHICLE_SEARCH_AREA

```c
// 0x45F6FB2EF464C2C6
void _TASK_VEHICLE_SEARCH_AREA(Entity p0, Entity p1, float speed, Hash drivingStyle, Vector3 min, Vector3 max, float p6, float p7, float p8, float p9, BOOL p10);
```

## Parameters
* **p0**:
* **p1**:
* **speed**:
* **drivingStyle**:
* **min**:
* **max**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:

## Research
```json
{
 "rva": "0x044CA0E0",
 "calls": 3,
 "arg_cells": 15,
 "return_cells": 0,
 "evidence": "1444d6c20: vehicle task ctor 1418295d0 bounded by two coords; 0xA7AB builds the same class from a script area, so this is the box form; scripts pass 0x100014 and (200,200,100,100) or (2,3,2,3); verb guessed | blind second reading: _TASK_VEHICLE_SAIL_TO_AREA"
}
```
