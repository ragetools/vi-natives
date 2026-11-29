---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_TEMP_ACTION_ADVANCED

```c
// 0x393BD1B3CEC6C703
void _TASK_VEHICLE_TEMP_ACTION_ADVANCED(Entity p0, Entity p1, int p2, int p3, BOOL p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044CA330",
 "calls": 14,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(ped, vehicle, action, time, bool, bool) -> FUN_1444d6470 -> FUN_1444d6230, the builder TASK_VEHICLE_TEMP_ACTION reaches through FUN_1444d61f0 with both bools false (script task 0xdb); scripts pass actions 4/5 and 3000 ms; sorts just before TASK_VEHICLE_TEMP_ACTION"
}
```
