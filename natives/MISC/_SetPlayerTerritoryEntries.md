---
ns: MISC
aliases: ["_SET_PINNED_MAP_ENTITY_RENDER_SETTINGS"]
confidence: rage.tools estimate low
---
## _SET_PLAYER_TERRITORY_ENTRIES

```c
// 0x5AABB75840D3E886
void _SET_PLAYER_TERRITORY_ENTRIES(int p0, Any p1, Any p2, Any p3, Any p4, int p5, BOOL p6, BOOL p7);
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
 "estimate": "MISC::_SET_PLAYER_TERRITORY_ENTRIES",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves a pinned map entity's render target (143c21b20, as _GET_SCRIPT_RENDER_ID_OF_MAP_ENTITY) and passes three script arrays; map-entity twin of another render-settings native; one caller passes hash 0x74546DE7, 28, -1, -1"
}
```
