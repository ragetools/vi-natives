---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _PLACE_OBJECT_ON_GROUND_PROPERLY_DEFERRED

```c
// 0xDB223C24C0253DD2
void _PLACE_OBJECT_ON_GROUND_PROPERLY_DEFERRED(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD5490",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "appends {entity 16 bytes, bool, bool} to queue DAT_1492dfa50/54/58 drained each frame by FUN_141a26690; PLACE_OBJECT_ON_GROUND_PROPERLY (0x4C16080) has the same 4-cell shape without the queue; this block holds the deferred twins (_PLACE_ENTITY_ON_GROUND_PROPERLY_DEFERRED just before it); scripts follow it with SET_ENTITY_SHOULD_FREEZE_WAITING_ON_COLLISION"
}
```
