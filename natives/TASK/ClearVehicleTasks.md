---
ns: TASK
confidence: rage.tools exe-behaviour+list-medium
---
## CLEAR_VEHICLE_TASKS

```c
// 0x6C140CF048131153
void CLEAR_VEHICLE_TASKS(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD890",
 "calls": 72,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "RDR2 name; vehicle task component FUN_144fe39f0, clears the tree at +0x90 (FUN_1403797b0), null-handle guard; scripts call it right after 0x7283; the only list name sorting CLEAR_VEHICLE_TASKS_SECONDARY < it < CLOSE_PATROL_ROUTE; 0x7283 (665 calls, +0x78 with immediate flag) then fits CLEAR_VEHICLE_TASKS_IMMEDIATELY"
}
```
