---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET_DEFERRED

```c
// 0x15BCF836160842C5
void _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET_DEFERRED(Entity p0, Vector3 p1, float p2, BOOL p3, BOOL p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03CD7190",
 "calls": 1247,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "queues {entity, vector, heading, bool, bool, float} in DAT_1492df860; FUN_141b74230 drains it via FUN_141b74350 -> FUN_141b74440, the core _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET and SET_ENTITY_COORDS_NO_OFFSET call; heading replaced by FLT_MAX when invalid; same 8-cell shape as _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET"
}
```
