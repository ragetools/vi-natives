---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_CATEGORY_GET_NUM_COLLECTED

```c
// 0x750584A25925483D
int _COLLECTABLE_CATEGORY_GET_NUM_COLLECTED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCEB00",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_CATEGORY_GET_NUM_COLLECTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (category) -> int: 141227f30 finds the category (141228130) and returns vfunc +0xc8, which 141227f60 sums over subcategories; a script divides it by a goal count and clamps to 0..1 (progress); bracket GET_DATA_VECTOR..0x7759..GET_NUM_FOUND"
}
```
