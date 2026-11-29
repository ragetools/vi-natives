---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_PINNED_MAP_ENTITY_RENDER_SETTINGS

```c
// 0x5AABB75840D3E886
void _SET_PINNED_MAP_ENTITY_RENDER_SETTINGS(int p0, Any p1, Any p2, Any p3, Any p4, int p5, BOOL p6, BOOL p7);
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
 "rva": "0x03C15B10",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "MAP::_SET_PINNED_MAP_ENTITY_RENDER_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (map entity id, HashString[], int[], int[], count, BOOL x3): FUN_143c246e0, the map-entity twin of 1490 (same three arrays; callers pass one hash 0x74546DE7, 28, -1, -1); stuntpromoterlaunchparty uses it on a pinned map entity (IS_MAP_ENTITY_PINNED); what the records set is unknown"
}
```
