---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_AS_MISSION_ENTITY_DEFERRED

```c
// 0x6F6F1BF6D2B4DF2C
void _SET_ENTITY_AS_MISSION_ENTITY_DEFERRED(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD7120",
 "calls": 14,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "appends {entity, bool, bool, current script thread id FUN_144f61e80} to queue DAT_1492df960/64/68; SET_ENTITY_AS_MISSION_ENTITY (0x3C12F00) has the same 4-cell shape; scripts call it with (e, 1, 1); sorts just before _SET_ENTITY_COORDS_AND_HEADING_NO_OFFSET_DEFERRED like the other deferred twins of this block"
}
```
