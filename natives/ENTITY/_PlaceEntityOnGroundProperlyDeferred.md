---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _PLACE_ENTITY_ON_GROUND_PROPERLY_DEFERRED

```c
// 0xFBAFD3343AD46B39
void _PLACE_ENTITY_ON_GROUND_PROPERLY_DEFERRED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD5410",
 "calls": 1491,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "resolves CEntity (class 0xB1389614) and queues {handle,bool} in DAT_1492df938; FUN_145a199d0 drains the queue calling FUN_145a19a90 which per entity type calls FUN_141cc8640/FUN_141a267b0(ent,10.0f,..) = the same ground-placement callees PLACE_ENTITY_ON_GROUND_PROPERLY uses; 1491 calls with (entity, bool)"
}
```
