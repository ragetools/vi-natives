---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _BREAK_ENTITY_FRAGMENT_AT_BONE

```c
// 0x6794003CE830F2E7
void _BREAK_ENTITY_FRAGMENT_AT_BONE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C05E80",
 "calls": 74,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, bone index, bool) -> 143c364b0: frag inst 144e258f0, bone->child 144e25cf0, then breaks the child 140f458b0 (bool=1: 14149a140); bone 0 restores 1415325d0. Scripts pass GET_ENTITY_BONE_INDEX_BY_NAME on vehicles with SET_VEHICLE_DOOR_BROKEN. Not OBJECT::BREAK_OBJECT_FRAGMENT_CHILD: OBJECT handlers sort in 0x4C1xxxx and this takes a bone"
}
```
