---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_COORDS_NO_OFFSET_DEFERRED

```c
// 0x8A3BB2FCB3507760
void _SET_ENTITY_COORDS_NO_OFFSET_DEFERRED(Entity p0, Vector3 p1, BOOL p2, BOOL p3, BOOL p4, float p5);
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
 "rva": "0x03CD7220",
 "calls": 1297,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "queues {entity, vector, 3 bools, float} in DAT_1492df780, drained by FUN_141b74230 into FUN_145872c60 -> FUN_141b74440 (the SET_ENTITY_COORDS_NO_OFFSET core); no heading; called with SET_ENTITY_ROTATION/HEADING"
}
```
