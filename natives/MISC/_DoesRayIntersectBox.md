---
ns: MISC
confidence: rage.tools estimate low
---
## _DOES_RAY_INTERSECT_BOX

```c
// 0x76517B4F83CD27C4
BOOL _DOES_RAY_INTERSECT_BOX(Vector3 p0, Vector3 p1, Vector3 p2, float p3, Entity p4, Any* p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E83ED0",
 "calls": 7,
 "arg_cells": 10,
 "return_cells": 1,
 "estimate": "MISC::_DOES_RAY_INTERSECT_BOX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 10 cells: native.cs wrapper passes (start, normalize(dir), GET_VOLUME_COORDS, GET_VOLUME_SCALE, outs) and reads hit point/normal/distance (<=5); shared.cs passes 0.65 and three out pointers; must sort between B92B and C7EE"
}
```
