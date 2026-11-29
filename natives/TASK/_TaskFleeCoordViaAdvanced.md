---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_FLEE_COORD_VIA_ADVANCED

```c
// 0x1DA56D83E2C2BCFF
void _TASK_FLEE_COORD_VIA_ADVANCED(Entity p0, Vector3 p1, int p2, Vector3 p3, Any p4, float p5, int p6, Entity p7);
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

## Research
```json
{
 "rva": "0x044C4ED0",
 "calls": 11,
 "arg_cells": 12,
 "return_cells": 0,
 "evidence": "(ped, coord, style, via coord, flags, float, int, entity) = 12 cells -> FUN_1444e95e0: FUN_145b4dbc0(flags | 0x400, ..., via) and script task 0x37, the flee task; the via point added to _TASK_FLEE_COORD_ADVANCED's extras; twin of 0x6387; VIA_ADVANCED sorts after ADVANCED and before TASK_FLEE_COORD_VIA"
}
```
