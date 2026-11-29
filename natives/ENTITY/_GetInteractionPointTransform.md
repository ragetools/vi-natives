---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_INTERACTION_POINT_TRANSFORM

```c
// 0x90764633157666D2
BOOL _GET_INTERACTION_POINT_TRANSFORM(Entity p0, int p1, Any* p2, Any* p3, BOOL p4);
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
 "rva": "0x03C0AFE0",
 "calls": 8,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_INTERACTION_POINT_TRANSFORM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, point hash, &vec, &vec, bool) -> bool: same archetype-extension lookup as 0x2990 (0x50-byte entries by hash), writes a position and a direction/rotation vector, bool = world space (always 1); scripts fall back to Global_E0 on failure; pair with 0x2990, COORDS < TRANSFORM"
}
```
