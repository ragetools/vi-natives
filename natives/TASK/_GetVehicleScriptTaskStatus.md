---
ns: TASK
confidence: rage.tools exe-behaviour
---
## _GET_VEHICLE_SCRIPT_TASK_STATUS

```c
// 0x4A9663B789EF56CA
unsigned int _GET_VEHICLE_SCRIPT_TASK_STATUS(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BF750",
 "calls": 61,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_1444f4dc0(vehicle, taskNumber): FUN_1444d1860 maps the GET_SCRIPT_TASK_STATUS numbers, FUN_141246980 finds it on the vehicle (FUN_140d35050), FUN_140be4f10 returns the status, 7 when absent; scripts test ==1 / !=8 with task 209; vehicle twin of GET_SCRIPT_TASK_STATUS beside _IS_VEHICLE_RUNNING_SCRIPT_TASK; sorts GET_TASK_COMBAT_READY_TO_SHOOT < it < HAS_*"
}
```
