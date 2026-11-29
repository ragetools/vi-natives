---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_CATEGORY_GET_NUM_DISCOVERED

```c
// 0x77594609CC7DA58C
int _COLLECTABLE_CATEGORY_GET_NUM_DISCOVERED(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CCEB60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_CATEGORY_GET_NUM_DISCOVERED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (category, subcategory) -> int: 143cea200 returns vfunc +0x108 of 1412d1fc0(cat, sub) (NUM_FOUND uses +0x80, NUM_TURNED_IN +0xa0); one call tests (0x715E7F2C, 0) <= 0 before starting content; which count is a guess"
}
```
