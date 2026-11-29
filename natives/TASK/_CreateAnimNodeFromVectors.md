---
ns: TASK
confidence: rage.tools estimate low
---
## _CREATE_ANIM_NODE_FROM_VECTORS

```c
// 0x483A2F32B3F2EC02
Any _CREATE_ANIM_NODE_FROM_VECTORS(Vector3 p0, Vector3 p1, float p2, float p3, BOOL p4);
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
 "rva": "0x04953170",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "TASK::_CREATE_ANIM_NODE_FROM_VECTORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vector, vector, int, int, bool) -> node: 142130d70 builds a 0xa0-byte node (vtable 14669eda8) from two vectors scaled by 1/32 and two ints; B407AF85 sets it as parameter 0xD5FA479C; meaning guessed"
}
```
