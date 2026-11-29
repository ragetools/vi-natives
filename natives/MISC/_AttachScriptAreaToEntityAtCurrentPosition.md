---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ATTACH_SCRIPT_AREA_TO_ENTITY_AT_CURRENT_POSITION

```c
// 0x12E3B40F13CFCC30
BOOL _ATTACH_SCRIPT_AREA_TO_ENTITY_AT_CURRENT_POSITION(int p0, Entity p1, BOOL p2, BOOL p3, int p4);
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
 "rva": "0x03C188B0",
 "calls": 43,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(area id, entity, BOOL, BOOL, bone or -1) -> bool: resolves area and entity (and the bone matrix via skeleton vfunc +0xa8 when bone >= 0), computes the area centre in the entity's frame and calls FUN_1418b3210(area, entity, bone, offset, b, b), the attach core; unlike _ATTACH_SCRIPT_AREA_TO_ENTITY (8 cells) no offset is passed, the current one is kept; sorts just before that name"
}
```
