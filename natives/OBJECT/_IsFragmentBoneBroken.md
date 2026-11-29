---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_FRAGMENT_BONE_BROKEN

```c
// 0xD336C4798690C1D2
BOOL _IS_FRAGMENT_BONE_BROKEN(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0EBB0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_FRAGMENT_BONE_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> bool: 143c2bc10 validates, then fragment instance 144e258f0, the child of the bone 144e25cf0 and 144e3f970(frag +0x170, child); callers pass GET_ENTITY_BONE_INDEX_BY_NAME results in robbery and graffiti scripts; estimate kept"
}
```
