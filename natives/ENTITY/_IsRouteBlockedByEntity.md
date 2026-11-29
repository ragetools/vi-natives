---
ns: ENTITY
confidence: rage.tools estimate low
---
## _IS_ROUTE_BLOCKED_BY_ENTITY

```c
// 0x3F58ACB10483A19D
BOOL _IS_ROUTE_BLOCKED_BY_ENTITY(Entity p0, Vector3 p1, Vector3 p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04460040",
 "calls": 3,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_IS_ROUTE_BLOCKED_BY_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, vecA, vecB) -> bool: 144482ab0 takes the entity's component (+0x9c, 1453c0100) half extents +0x100..+0x108 plus 0.03 and tests the segment against that box (14476b840); a camera script passes two offsets from the cam; sorts before C64D only if that low name is wrong"
}
```
