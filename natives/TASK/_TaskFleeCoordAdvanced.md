---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_FLEE_COORD_ADVANCED

```c
// 0xE66892DEEDA3D25F
void _TASK_FLEE_COORD_ADVANCED(Entity p0, Vector3 p1, int p2, BOOL p3, float p4, int p5, Entity p6);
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
 "rva": "0x044C4E30",
 "calls": 138,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "(ped, vec, style, flags, float, int, entity) -> FUN_145b4dac0 -> FUN_145b4dbc0 + FUN_141a5f680 task 0x37, the flee task TASK_FLEE_COORD builds (its FUN_1444e9440 hardcodes the float/int as -1.0f/-1, this native takes them); sorts before TASK_FLEE_COORD_VIA so it is not the RDR TASK_FLEE_FROM_COORD"
}
```
