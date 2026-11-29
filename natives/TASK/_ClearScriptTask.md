---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_SCRIPT_TASK

```c
// 0xA270090D76B26A72
void _CLEAR_SCRIPT_TASK(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BD690",
 "calls": 614,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_1444f7310(ped, taskType, bool): FUN_1444d1860 maps the script task number, FUN_141f7d210 finds that task on the ped, FUN_1444f73b0 aborts it at priority 0 then 1; called with the same numbers given to GET_SCRIPT_TASK_STATUS (78, 141, 199, 209); the only verb-first form between CLEAR_PED_TASKS and CLEAR_SEQUENCE_TASK"
}
```
