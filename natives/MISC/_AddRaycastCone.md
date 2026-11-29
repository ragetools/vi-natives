---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_RAYCAST_CONE

```c
// 0x1901FB8088931194
Any _ADD_RAYCAST_CONE(Vector3 p0, Vector3 p1, float p2, float p3, float p4);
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
 "rva": "0x03C04D30",
 "calls": 29,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "MISC::_ADD_RAYCAST_CONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (position, unit direction, float, float, float) -> id; 143c38090 fills a descriptor with defaults (500, 5000, 0.001, 3.0...) and 141ab1c10 registers it; scripts then call 0xCA35(id, 1/4); between ADD_OWNED_EXPLOSION and ADD_ROPE; the noun is a guess"
}
```
