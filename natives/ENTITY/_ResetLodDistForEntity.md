---
ns: ENTITY
confidence: rage.tools estimate low
---
## _RESET_LOD_DIST_FOR_ENTITY

```c
// 0x75EDE2B7C4BC2672
void _RESET_LOD_DIST_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11E20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_RESET_LOD_DIST_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 143c28b20: for vehicle/ped/object (type 2..4) zeroes the 16 bytes +0x70 of component 1412b3d10; name from the earlier estimate, unverified"
}
```
