---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _IS_VEHICLE_RUNNING_SCRIPT_TASK

```c
// 0x43C713462465671F
BOOL _IS_VEHICLE_RUNNING_SCRIPT_TASK(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C0C60",
 "calls": 119,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_1444f3c60(vehicle, taskType): FUN_1444d1860 maps the script task number, FUN_141246980 looks it up on the vehicle AI; called with the vehicle a ped is using and task numbers 203/209/210/223/245 also given to GET_SCRIPT_TASK_STATUS"
}
```
