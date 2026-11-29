---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_LAST_DRAWN_ROTATION_OF_ENTITY_BONE

```c
// 0xE3EDB5DDBDE4CB12
Entity _GET_LAST_DRAWN_ROTATION_OF_ENTITY_BONE(Entity p0, int p1, BOOL p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C0B5E0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "(entity, bone index, bool, rotation order) -> vector: same skeleton path as 0x7F9A (vfunc +0xa8, bone < +0x1d4, LOD component 144d9fa40, 144eaac60 global matrix); the caller builds a camera rotation at bone 21030 with GET_PED_BONE_COORDS and rotation order 2; wording follows 0x7F9A"
}
```
