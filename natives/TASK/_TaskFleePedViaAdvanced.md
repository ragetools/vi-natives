---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_FLEE_PED_VIA_ADVANCED

```c
// 0x6387B378476E7A0A
void _TASK_FLEE_PED_VIA_ADVANCED(Entity p0, Entity p1, int p2, Vector3 p3, BOOL p4, float p5, int p6, Entity p7);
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
 "rva": "0x044C5120",
 "calls": 38,
 "arg_cells": 12,
 "return_cells": 0,
 "evidence": "(ped, ped, style, via coord, flags, float, int, entity) = 12 cells -> FUN_1444e9070: flees from the target ped's position (the source's if absent) via FUN_145b4dbc0(flags | 0x400, ..., via), script task 0x37; twin of 0x1DA5; sorts after TASK_FLEE_FROM_PED (0xEEA3) and before TASK_FLEE_PED_VIA"
}
```
