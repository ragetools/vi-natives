---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_CLEAR_ITEM_INTERACTION

```c
// 0x32E3EBB80583BA39
Entity _TASK_CLEAR_ITEM_INTERACTION(Entity p0, BOOL p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044BD1D0",
 "calls": 163,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "FUN_1444f7900(out, ped, b1, b2, b3): finds the ped interaction (FUN_14114eb90 or FUN_140d6b730), b2 writes its item entity to out, b1 ends it now (FUN_14573c3b0) else FUN_145712dc0(., 7); called after IS_PED_RUNNING_TASK_ITEM_INTERACTION and after deleting _GET_ITEM_INTERACTION_ENTITY_FROM_PED; sorts below TASK_CLEAR_LOOK_AT"
}
```
