---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_AMBIENT_SPAWN_GROUP_ITEMS_IN_AREA_ENABLED

```c
// 0x9BC489587F2FAA6A
void _SET_AMBIENT_SPAWN_GROUP_ITEMS_IN_AREA_ENABLED(Vector3 p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045061B0",
 "calls": 245,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_AMBIENT_SPAWN_GROUP_ITEMS_IN_AREA_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec, radius, bool): FUN_1417e26e0(pos, r, b, 1, 0) visits records near pos and sets +0x5D on every child whose shape contains the point; radii 5-15; noun unsettled"
}
```
