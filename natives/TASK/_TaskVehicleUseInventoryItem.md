---
ns: TASK
confidence: rage.tools estimate low
---
## _TASK_VEHICLE_USE_INVENTORY_ITEM

```c
// 0x26DCE7A7FFB4EFE4
BOOL _TASK_VEHICLE_USE_INVENTORY_ITEM(Entity p0, Any* p1, int p2, Any* p3, Any* p4);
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
 "estimate": "TASK::_TASK_VEHICLE_USE_INVENTORY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &item 0x60 bytes, inventoryId, &outGuid, &out) -> bool: 1444d58c0 resolves the ped (1407ba630), looks the inventory up in DAT_14a922bd8 (140b44d50), then builds the enter-vehicle tasks 1444d5d90/1444d60b0 (as 0x4853); scripts pass _INVENTORY_GET_INVENTORY_ID_FROM_PED(player) and keep a Guid; bracket TASK_VEHICLE_TEMP_ACTION..TASK_WALK_AWAY"
}
```
