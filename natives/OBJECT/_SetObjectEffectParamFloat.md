---
ns: OBJECT
aliases: ["_SET_OBJECT_ANIM_FLOAT"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_OBJECT_EFFECT_PARAM_FLOAT

```c
// 0x95D8CC32BFAFCE0B
void _SET_OBJECT_EFFECT_PARAM_FLOAT(Entity p0, Hash group, Hash p2, float value);
```

## Parameters
* **p0**:
* **group**:
* **p2**:
* **value**:

## Research
```json
{
 "rva": "0x04C17070",
 "calls": 115,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Same keyed param map as _GET_OBJECT_EFFECT_PARAM_FLOAT (component 144d9fa40, render-buffer slot, key group<<32|name) written with a float via 144f82240; 115 calls with group 0x2DEEFADD and values 0..1; sits between the bool and int setters",
 "estimate": "OBJECT::_SET_OBJECT_ANIM_FLOAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash, hash, float): component by +0x9c (144d9fa40), current buffered sub-object, 144f82240(sub+0xa8, key hash1<<32|hash2, value); hash1 is 0x2DEEFADD, hash2 mostly 0x6C041910 (neither resolves); F96D (bool) < 95D8 (float) < 76F4 (int) gives BOOL<FLOAT<INT inside SET_OBJECT_ALLOW_LOW_LOD_BUOYANCY..SET_OBJECT_FORCE_VEHICLES_TO_AVOID; the subject word ANIM is a guess"
}
```
