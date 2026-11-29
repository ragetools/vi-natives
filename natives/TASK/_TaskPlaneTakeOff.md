---
ns: TASK
aliases: ["TASK_PLANE_TAXI"]
confidence: rage.tools exe-behaviour-medium
---
## _TASK_PLANE_TAKE_OFF

```c
// 0xBF6EE7295731A94A
void _TASK_PLANE_TAKE_OFF(Entity p0, Entity p1, Vector3 p2, Vector3 p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C7A40",
 "calls": 8,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "(ped, plane, vector, vector, float) = 9 cells -> FUN_1444e09d0, vehicle mission via FUN_141b7e490 with script task 0x94 (TASK_PLACE_CARRIED_ENTITY_ON_MOUNT 0x91 < 0x94 < TASK_PUT_PED_DIRECTLY_INTO_MELEE 0x9f, so a PLANE_* task); scripts pass the plane's current coords as the start and a runway end (planesmuggling), so take-off rather than landing; TASK_PLANE_TAXI is 8 cells",
 "scripthook_vi_guess": "TASK_PLANE_TAXI",
 "scripthook_vi_confidence": "inferred-medium"
}
```
