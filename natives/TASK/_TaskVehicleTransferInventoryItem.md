---
ns: TASK
aliases: ["_TASK_VEHICLE_USE_INVENTORY_ITEM"]
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_TRANSFER_INVENTORY_ITEM

```c
// 0x26DCE7A7FFB4EFE4
BOOL _TASK_VEHICLE_TRANSFER_INVENTORY_ITEM(Entity p0, Any* p1, int p2, Any p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x044CA490",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "TASK::_TASK_VEHICLE_TRANSFER_INVENTORY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "1444d58c0: resolves the ped, looks the inventory up by id (DAT_14a922bd8), finds the item and builds the same item/vehicle interaction task; gamemodes calls it with _INVENTORY_GET_INVENTORY_ID_FROM_PED, else 0x4853 on the same struct"
}
```
