---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _START_PTFX_LOOPED_ON_ENTITY_BONE

```c
// 0x4F8D9BFB6F7973B3
int _START_PTFX_LOOPED_ON_ENTITY_BONE(int p0, Entity p1, int p2, Vector3 p3, Vector3 p4, float p5, BOOL p6, BOOL p7, BOOL p8, BOOL p9, int p10);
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
* **p8**:
* **p9**:
* **p10**:

## Return value

## Research
```json
{
 "rva": "0x03C16F00",
 "calls": 79,
 "arg_cells": 14,
 "return_cells": 1,
 "evidence": "14 cells -> handle: (name, entity, bone index, offset, rot, scale, 3 axis bools, unused); scripts feed GET_ENTITY_BONE_INDEX_BY_NAME/GET_PED_BONE_INDEX; ON_ENTITY_BONE sorts before ON_ENTITY as the addresses require"
}
```
