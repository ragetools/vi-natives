---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_ATTACHED_ENTITIES_OF_TYPE

```c
// 0x6476C36EF626339C
void _REMOVE_ATTACHED_ENTITIES_OF_TYPE(Entity p0, int p1, BOOL p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C10AF0",
 "calls": 16,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(entity, type, bool, int): 14522cfc0 lists up to 6 attached entities, each with 1401e85d0(e) == type is passed to 140a0b590 (bool and int choose the path); literals type 9/4/6/3; bracket REMOVE_ALL_SHOCKING_EVENTS.._REMOVE_CHILD_GOAL_CONTEXT"
}
```
