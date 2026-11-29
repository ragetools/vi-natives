---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE

```c
// 0x57CE79C1E5D77DA6
int _TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY_BONE(int p0, Entity p1, int p2, Vector3 p3, Vector3 p4, float p5, BOOL p6, BOOL p7, BOOL p8, BOOL p9, int p10);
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
 "rva": "0x03C17950",
 "calls": 10,
 "arg_cells": 14,
 "return_cells": 1,
 "evidence": "14 cells -> bool: (name, entity, bone, offset, rot, scale, 3 axis bools, unused), right after START_PARTICLE_FX_NON_LOOPED_AT_COORD, which sorts only as TRIGGER_PARTICLE_FX_NON_LOOPED_AT_COORD (maps); bone index from GET_ENTITY_BONE_INDEX_BY_NAME; before _UNPIN_MAP_ENTITY"
}
```
