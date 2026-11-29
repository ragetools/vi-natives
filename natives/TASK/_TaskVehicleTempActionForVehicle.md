---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_VEHICLE_TEMP_ACTION_FOR_VEHICLE

```c
// 0x54FFAD20089058F9
void _TASK_VEHICLE_TEMP_ACTION_FOR_VEHICLE(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CA3C0",
 "calls": 83,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle, action, time) -> FUN_1444d6430 -> FUN_1444d6230 with no ped and both bools false, the TASK_VEHICLE_TEMP_ACTION builder; scripts pass _TAG_GET_VEHICLE results, actions 4/5/7/8, 1500/3000 ms; sorts after 0x393B and before TASK_VEHICLE_TEMP_ACTION"
}
```
