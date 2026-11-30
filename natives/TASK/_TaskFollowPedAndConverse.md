---
ns: TASK
aliases: ["TASK_FOLLOW_POINT_ROUTE"]
confidence: rage.tools exe-behaviour-medium
---
## _TASK_FOLLOW_PED_AND_CONVERSE

```c
// 0x11DECFABEA00D8D0
void _TASK_FOLLOW_PED_AND_CONVERSE(Entity p0, Ped p1, Any p2, Any p3, Any* p4, Any p5, Any p6, Any p7);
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
 "rva": "0x044C57F0",
 "calls": 99,
 "arg_cells": 10,
 "return_cells": 0,
 "evidence": "(ped, ped, 6-cell struct) -> FUN_1444e8010 -> FUN_1444d4b10, the helper shared only with TASK_FOLLOW_AND_CONVERSE_WITH_PED and TASK_WANDER_AND_CONVERSE_WITH_PED (script task 0x3c, task-0xdd setter FUN_144b34870); scripts pass the player as target; sorts between TASK_FOLLOW_PAVEMENT_TO_COORD and TASK_FOLLOW_TO_OFFSET_OF_ENTITY",
 "scripthook_vi_guess": "TASK_FOLLOW_POINT_ROUTE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
