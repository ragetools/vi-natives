---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_INTERACTION_POINT_COORDS

```c
// 0x29903C7A0C637A32
BOOL _GET_INTERACTION_POINT_COORDS(Entity p0, int p1, Any* p2, Any* p3, Any* p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x03C0AF60",
 "calls": 5,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_INTERACTION_POINT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "143c2f2d0: archetype extension (vfunc +0x120, slot 0x14a95df40), hash table of points keyed by pointHash; writes two vectors and a bool. shared.cs calls it right after 0x9076 with the same entity and hash."
}
```
