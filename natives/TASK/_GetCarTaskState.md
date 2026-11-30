---
ns: TASK
aliases: ["_GET_BOAT_DRIVE_TASK_STATE"]
confidence: rage.tools estimate low
---
## _GET_CAR_TASK_STATE

```c
// 0xC6FC12853E50A12C
int _GET_CAR_TASK_STATE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BE5C0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_CAR_TASK_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f6330: vehicle intelligence task 0x1e2, returns task+0x250 (0 when absent); scripts call it after 0xBCC93DCE on the vehicle and compare the state with 3 and 4."
}
```
