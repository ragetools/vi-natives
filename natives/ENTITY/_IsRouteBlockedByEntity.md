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
 "estimate_evidence": "Resolves the entity's bound (half extents +0x100.. +0.03) and tests the segment start-end against that box; shared.cs camera code tests a line from a point to a camera-offset point against an entity"
}
```
