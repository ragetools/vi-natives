---
ns: TASK
aliases: ["_SET_COMBAT_TARGET_AREA"]
confidence: rage.tools exe-behaviour+list-medium
---
## SET_COVER_TASK_TARGET

```c
// 0x32EE013EC1515AEE
void SET_COVER_TASK_TARGET(Any p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x044C2BC0",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "handler takes the lock and does nothing, like the GTA V command that never shipped; 8 cells = ped, other ped, vehicle, vector as that command takes; calls pass (ped, PLAYER_PED_ID, null, null) and the other is followed by TASK_PUT_PED_DIRECTLY_INTO_COVER; rests on signature and call sites only"
}
```
