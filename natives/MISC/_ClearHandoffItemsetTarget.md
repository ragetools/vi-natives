---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_ITEMSET_TARGET

```c
// 0x36EB3900A8A0EB2F
BOOL _CLEAR_HANDOFF_ITEMSET_TARGET(Any p0, Any p1, Entity p2, int p3, BOOL p4);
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
 "rva": "0x0445CCF0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "MISC::_CLEAR_HANDOFF_ITEMSET_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64, unused, entity, int, bool) -> bool via 144487b80 (DAT_14ab5d000, 141930a50, 1433ee480); called next to CREATE_ITEMSET and _GET_ENTITIES_NEAR_POINT; a placeholder name that keeps the order"
}
```
