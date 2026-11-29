---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_KNOCKED_OUT_SET_DURATION

```c
// 0x1E908484004ADF5C
void _TASK_KNOCKED_OUT_SET_DURATION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C6FB0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, int) -> FUN_1444e3260: finds task type 7 (the task TASK_KNOCKED_OUT reuses via FUN_1400febc0(..., 7)) and FUN_145815a70 stores now (DAT_14abbef40) and the int as a timer at +0x220; RDR2 unofficial _TASK_KNOCKED_OUT_SET_DURATION, here in ms (100, -1, 0)"
}
```
