---
ns: ENTITY
aliases: ["_GET_HEADING_OF_ENTITY_BONE"]
confidence: rage.tools exe-behaviour
---
## _GET_WORLD_ROTATION_OF_ENTITY_BONE

```c
// 0x8D09B8C0C54C5889
Vector3 _GET_WORLD_ROTATION_OF_ENTITY_BONE(Entity p0, int p1, BOOL p2, int p3);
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
 "rva": "0x03C0CD60",
 "calls": 13,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "(entity, boneIndex, bool, rotOrder) -> Vector3: 143c2d9c0 checks bone < skeleton +0x1d4, reads the bone world orientation (default identity quat 0,0,0,1; the bool picks the ragdoll/fragment skeleton via 144d9fa40), then 145efb3e0(quat, order) is quat->euler with a 6-way rotation-order switch; sorts right after GET_WORLD_POSITION_OF_ENTITY_BONE, the position twin"
}
```
