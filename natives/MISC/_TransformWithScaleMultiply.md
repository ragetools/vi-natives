---
ns: MISC
aliases: ["VECTOR_TRANSFORM_PRODUCT"]
confidence: rage.tools exe-ghidra-medium
---
## _TRANSFORM_WITH_SCALE_MULTIPLY

```c
// 0xB58652BD3DB0AEAE
Any _TRANSFORM_WITH_SCALE_MULTIPLY(Vector3 p0, Any p1, Any p2, Entity p3, Any p4, Any p5, Any p6, Any p7, Entity p8);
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
* **p8**:

## Return value
Returns 6 cells.

## Research
```json
{
 "rva": "0x04D02A40",
 "calls": 1,
 "arg_cells": 12,
 "return_cells": 6,
 "evidence": "pure math, no lock: two 48-byte (quaternion, position, scale) transforms in, one out; callee multiplies scales, rotates B's scaled position by A's quaternion (cross-product form) and composes quaternions; beside _TRANSFORM_* natives",
 "estimate": "MISC::VECTOR_TRANSFORM_PRODUCT",
 "estimate_confidence": "low"
}
```
