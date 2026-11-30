---
ns: ANIMSCRIPT
aliases: ["_FILL_VECTOR_ARRAY_FROM_PAIR"]
confidence: rage.tools estimate low
---
## _EVALUATE_NODE_TRANSFORMS

```c
// 0x6F5B59BCB9B49AD4
void _EVALUATE_NODE_TRANSFORMS(Any p0, Any p1, Any p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03ED6F50",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ANIMSCRIPT::_EVALUATE_NODE_TRANSFORMS",
 "estimate_confidence": "low",
 "estimate_evidence": "Marks the out array's script-heap page dirty, then 143ED6FF0 runs quaternion/vector math over array entries (count +8, data +0x28) writing results; one call site, no order window."
}
```
