---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY

```c
// 0xECCBF9DEA3198DF7
int _TRIGGER_PARTICLE_FX_NON_LOOPED_ON_ENTITY(int p0, Entity p1, Vector3 p2, Vector3 p3, float p4, BOOL p5, BOOL p6, BOOL p7, BOOL p8, int p9);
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

## Return value

## Research
```json
{
 "rva": "0x03C17A30",
 "calls": 11,
 "arg_cells": 13,
 "return_cells": 1,
 "evidence": "13 cells -> bool: (name, entity, offset, rot, scale, 3 axis bools, unused), the entity variant of 57CE; ON_ENTITY_BONE < ON_ENTITY matches address order"
}
```
