---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_LOCAL_BOUNDING_BOX

```c
// 0x5BEB396E809C3855
void _GET_ENTITY_LOCAL_BOUNDING_BOX(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C0A2B0",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, &min, &max) -> 143c2fec0: entity vfunc +0x230 fills two vectors; scripts take abs(max-min). Between GET_ENTITY_HEIGHT and GET_ENTITY_LOD_DIST (\"LOC\" < \"LOD\")"
}
```
