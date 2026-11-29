---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_IS_FOCUS_TARGET

```c
// 0x676986FEB9A66C53
void _SET_ENTITY_IS_FOCUS_TARGET(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C143D0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_IS_FOCUS_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, BOOL): component 0x3B (FUN_1412b3d10, created via FUN_14052a0c0 type 0x3b), FUN_1412b3d80(comp, 0x1c, BOOL) sets flag 28 of its 33-flag set (SET_ENTITY_CUSTOM_PICKUP_RADIUS uses flag 0x1e of the same set); bankheistsetup sets it with 3301 right after registering an interactive focus (0x2C9D74213EE6EBC6) on the entity; bracket SET_ENTITY_INVINCIBLE..SET_ENTITY_IS_TARGET_PRI"
}
```
