---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_FILLOUT_BUY_AWARD_INFO

```c
// 0x3ACEE1955E2D7A53
BOOL _ITEMDATABASE_FILLOUT_BUY_AWARD_INFO(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8CD30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_FILLOUT_BUY_AWARD_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (award, &struct, 0); script calls it only after ITEMDATABASE_IS_BUYABLE_AWARD_VALID succeeds; callee unreadable (Ghidra I/O error); sits between _FILLOUT_BUY_AWARD_ACQUIRE_COSTS and _FILLOUT_BUY_AWARD_UI_DATA"
}
```
