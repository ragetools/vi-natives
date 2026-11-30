---
ns: ENTITY
confidence: rage.tools exe-ghidra-medium
---
## _GET_LAST_DRAWN_POSITION_OF_ENTITY_BONE

```c
// 0x7F9A6E15A1DEBEED
Vector3 _GET_LAST_DRAWN_POSITION_OF_ENTITY_BONE(Entity p0, int boneIndex);
```

## Parameters
* **p0**:
* **boneIndex**:

## Return value

## Research
```json
{
 "rva": "0x03C0B570",
 "calls": 98,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "Entity skeleton (vfunc +0xa8), bone < count, reads the bone's global matrix translation, computing it (144da5ae0, shared with _GET_LAST_DRAWN_ROTATION_OF_ENTITY_BONE) when unmapped. Scripts pass GET_ENTITY_BONE_INDEX_BY_NAME/GET_PED_BONE_INDEX and use the vector.",
 "estimate": "ENTITY::_GET_LAST_DRAWN_POSITION_OF_ENTITY_BONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> vector via 143c2eaa0: skeleton (vfunc +0xa8), bone < count +0x1d4, reads the bone's global matrix translation, computing it (144da5ae0) when unmapped. 98 calls with GET_ENTITY_BONE_INDEX_BY_NAME / GET_PED_BONE_INDEX. Only the bone-position reading is solid; the wording is forced by order"
}
```
