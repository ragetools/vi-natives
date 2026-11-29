---
ns: ENTITY
confidence: rage.tools estimate low
---
## _HAS_TRACKED_COUNT_EXCEEDED_FOR_ENTITY

```c
// 0x93B20676CEE6B075
BOOL _HAS_TRACKED_COUNT_EXCEEDED_FOR_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0D4F0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ENTITY::_HAS_TRACKED_COUNT_EXCEEDED_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int) -> bool: 1418e0000 gets the entity component of type DAT_1492d7a14 (144e8f430) and returns +0xc > n; every call passes 0, near SET_CAM_ACTIVE/RENDER_SCRIPT_CAMS and blackboard bools; sorts after _HAS_ROUTE_IN_GPS_SLOT"
}
```
