---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_ALL_BLOCKING_SPHERES_NEAR_COORD

```c
// 0x0BEF45D465F8523F
void _REMOVE_ALL_BLOCKING_SPHERES_NEAR_COORD(Vector3 coords, float radius);
```

## Parameters
* **coords**:
* **radius**:

## Research
```json
{
 "rva": "0x045053F0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_142d08970 removes from 0xC450's sphere list every entry whose centre lies within the radius (squared distance), running FUN_142d088b0 on it; discoverables passes a script area position and 40.0.",
 "estimate": "PLAYER::_REMOVE_ALL_BLOCKING_SPHERES_NEAR_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Vector3, radius) -> void: FUN_142d08970 removes from 0xC450's sphere list every entry whose centre lies within the radius, running FUN_142d088b0 on it first; one call (coords, 40.0) in discoverables; must sort after 0xC450 and before REMOVE_AMBIENT_AVOIDANCE_RESTRICTION"
}
```
