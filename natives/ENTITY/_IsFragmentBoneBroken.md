---
ns: ENTITY
confidence: rage.tools exe-ghidra-medium
---
## _IS_FRAGMENT_BONE_BROKEN

```c
// 0xD336C4798690C1D2
BOOL _IS_FRAGMENT_BONE_BROKEN(Entity p0, int boneIndex);
```

## Parameters
* **p0**:
* **boneIndex**:

## Return value

## Research
```json
{
 "rva": "0x03C0EBB0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, bone) -> fragment instance (144e258f0), the fragment child of the bone (shared with _BREAK_ENTITY_FRAGMENT_AT_BONE); true when that child's slot in frag +0x170 -> +0x180 is -1. Scripts pass GET_ENTITY_BONE_INDEX_BY_NAME and test it beside HAS_OBJECT_BEEN_BROKEN.",
 "estimate": "OBJECT::_IS_FRAGMENT_BONE_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> bool: 143c2bc10 validates, then fragment instance 144e258f0, the child of the bone 144e25cf0 and 144e3f970(frag +0x170, child); callers pass GET_ENTITY_BONE_INDEX_BY_NAME results in robbery and graffiti scripts; estimate kept"
}
```
