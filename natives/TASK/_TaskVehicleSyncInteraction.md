---
ns: TASK
aliases: ["_TASK_VEHICLE_SEAT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_VEHICLE_SYNC_INTERACTION

```c
// 0x485347F7F7732E64
BOOL _TASK_VEHICLE_SYNC_INTERACTION(Ped p0, Any* data);
```

## Parameters
* **p0**:
* **data**:

## Return value

## Research
```json
{
 "rva": "0x044CA2C0",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Added to ped sequences after TASK_FOLLOW_NAV_MESH_TO_COORD with a struct pointer; reaches the entity-interaction registration helper and returns a bool. Name only fits the sort window. | third blind reading agrees: _TASK_VEHICLE_STORAGE_INTERACTION"
}
```
