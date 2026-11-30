---
ns: MISC
aliases: ["VECTOR_TRANSFORM_VECTOR"]
confidence: rage.tools exe-ghidra-medium
---
## _TRANSFORM_WITH_SCALE_POINT

```c
// 0x28BFE725421EEFC9
Vector3 _TRANSFORM_WITH_SCALE_POINT(Any p0, Any p1, Any p2, Any p3, Entity p4, Vector3 p5);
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
 "rva": "0x04D02AE0",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 2,
 "evidence": "pure math: (quaternion, position, scale) transform + vector in, vector out; callee computes q*(scale*point)+position via the 2*cross quaternion rotation; sibling of _TRANSFORM_POINT",
 "estimate": "MISC::VECTOR_TRANSFORM_VECTOR",
 "estimate_confidence": "low"
}
```
