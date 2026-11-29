---
ns: PLAYER
confidence: rage.tools estimate low
---
## _HAS_ENTITY_FRAGMENT_PART_BROKEN

```c
// 0x36281907A619C964
BOOL _HAS_ENTITY_FRAGMENT_PART_BROKEN(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502670",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_HAS_ENTITY_FRAGMENT_PART_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bone index) -> bool: FUN_144515ee0 resolves the entity, accepts types 2-4, bounds index < fragment type (vfunc +0xa8) +0x1d4 and returns FUN_145318280(entity, index); called with GET_ENTITY_BONE_INDEX_BY_NAME, FIX_OBJECT_FRAGMENT, SET_ENTITY_HEALTH"
}
```
