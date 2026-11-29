---
ns: TASK
confidence: rage.tools estimate medium
---
## _CLEAR_VEHICLE_TASKS

```c
// 0x7283AAD6EBE439B3
void _CLEAR_VEHICLE_TASKS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD7D0",
 "calls": 665,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_CLEAR_VEHICLE_TASKS",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among CLEAR_PED_TASKS_IMMEDIATELY < CLEAR_PED_TASKS < CLEAR_SCRIPT_TASK < CLEAR_SEQUENCE_TASK < CLEAR_VEHICLE_TASKS < CLEAR_VEHICLE_TASKS_SECONDARY < CLOSE_PATROL_ROUTE < CLOSE_SEQUENCE_TASK < CUFF_PED; "
}
```
