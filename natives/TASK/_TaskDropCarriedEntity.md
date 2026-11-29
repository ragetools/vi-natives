---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_DROP_CARRIED_ENTITY

```c
// 0x3DDECB7038C26DBE
void _TASK_DROP_CARRIED_ENTITY(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C4BD0",
 "calls": 320,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, struct*) -> FUN_1444e9c40 builds a pooled task from the struct (flags f_0, entity f_4 plus an entity list, optional coord on flag 1, target entity+offset on flag 0x10) and gives it via FUN_141a5f680 type 0x28; callers fill f_4 from _GET_FIRST_ENTITY_PED_IS_CARRYING or after _SET_ENTITY_CARRYING_FLAG; bracket TASK_COWER..TASK_DUCK rules out PLACE_/PICKUP_ verbs"
}
```
