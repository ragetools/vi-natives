---
ns: COLLECTABLE
confidence: rage.tools estimate medium
---
## _COLLECTABLE_GET_NUM_TURNED_IN

```c
// 0x2BB9115365FC0DD5
int _COLLECTABLE_GET_NUM_TURNED_IN(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF440",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_NUM_TURNED_IN",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among COLLECTABLE_CATEGORY_GET_NUM_TURNED_IN < COLLECTABLE_GET_CATEGORY < COLLECTABLE_GET_NUM_FOUND < COLLECTABLE_GET_SUBCATEGORY < COLLECTABLE_GET_NUM_TURNED_IN < COLLECTABLE_INCREMENT_NUM_FOUND < COUNT_PEDS_IN_COMBAT_WITH_TARGET_WITHIN_RADIUS < COUNT_PEDS_IN_COMBAT_WITH_TARGET < PRINTINT; "
}
```
