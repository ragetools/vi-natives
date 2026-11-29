---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_OBJECT_ANIM_FLOAT

```c
// 0x95D8CC32BFAFCE0B
void _SET_OBJECT_ANIM_FLOAT(Entity p0, int p1, int p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C17070",
 "calls": 115,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_ANIM_FLOAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, hash, float): component by +0x9c (144d9fa40), current buffered sub-object, 144f82240(sub+0xa8, key hash1<<32|hash2, value); hash1 is 0x2DEEFADD, hash2 mostly 0x6C041910 (neither resolves); F96D (bool) < 95D8 (float) < 76F4 (int) gives BOOL<FLOAT<INT inside SET_OBJECT_ALLOW_LOW_LOD_BUOYANCY..SET_OBJECT_FORCE_VEHICLES_TO_AVOID; the subject word ANIM is a guess"
}
```
