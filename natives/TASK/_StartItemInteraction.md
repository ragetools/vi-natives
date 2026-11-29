---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _START_ITEM_INTERACTION

```c
// 0xABA16E88DDC31078
BOOL _START_ITEM_INTERACTION(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044C40D0",
 "calls": 34,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, &struct) -> bool: FUN_1444ec7d0 reads an item hash (f_4) and object (f_50) from the struct and through FUN_1444ece90 drives the item-interaction task 0x162 (FUN_140d6b730, FUN_1430847e0); START_TASK_ITEM_INTERACTION is taken (0xF9A6FCBE); sorts between SET_WAYPOINT_OFF and STOP_ANIM_PLAYBACK"
}
```
