---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_RENDER_SETTINGS

```c
// 0x1490BD4CB4A1F498
void _SET_ENTITY_RENDER_SETTINGS(Entity p0, Any p1, Any p2, Any p3, Any p4, int p5, BOOL p6, BOOL p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x03C14BC0",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_RENDER_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, HashString[], int[], int[], count, BOOL, BOOL): FUN_143c24720 builds count 0x38-byte records from three script arrays (callers pass one hash, 28, -1, -1); same shape as 5AAB (map entity variant); sorts after SET_ENTITY_RENDER_SCORCHED, before _SET_ENTITY_ROTATION_PARALLEL_TO_LINE; what the records set is unknown"
}
```
