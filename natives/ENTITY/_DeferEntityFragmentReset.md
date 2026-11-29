---
ns: ENTITY
confidence: rage.tools estimate low
---
## _DEFER_ENTITY_FRAGMENT_RESET

```c
// 0xC4E16243430F7907
void _DEFER_ENTITY_FRAGMENT_RESET(Entity p0, BOOL p1, int p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD0070",
 "calls": 399,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_DEFER_ENTITY_FRAGMENT_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept, nothing new: queue 0x1492df9d8 of {entity, bool, int, bool} flushed by 0x140f266a0; bracket CREATE_CAMERA_WITH_PARAMS..DESTROY_CAM holds the name; effect unidentified"
}
```
