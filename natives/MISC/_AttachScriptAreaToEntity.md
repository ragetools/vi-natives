---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ATTACH_SCRIPT_AREA_TO_ENTITY

```c
// 0x4A67294CC5D220DF
BOOL _ATTACH_SCRIPT_AREA_TO_ENTITY(int p0, Entity p1, Vector3 p2, BOOL p3, BOOL p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03C18930",
 "calls": 1086,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "area id, entity (CEntity), vector offset, bool, bool, int -> 1418b3180: resolves the area (1413975d0) and entity (140350170), calls 1418b3210(area, entity, int, offset, b, b), returns 1 on success; scripts call it right after _CREATE_SCRIPT_AREA with an entity and Global offset; 1086 calls next to GET_ENTITY_COORDS"
}
```
