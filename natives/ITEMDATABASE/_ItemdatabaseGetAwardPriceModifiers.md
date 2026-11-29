---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_AWARD_COST_MODIFIERS"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_AWARD_PRICE_MODIFIERS

```c
// 0x5C7B18AA17E2FC87
BOOL _ITEMDATABASE_GET_AWARD_PRICE_MODIFIERS(unsigned int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D220",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_AWARD_PRICE_MODIFIERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, &array, 0) via 143339a50 then the array writer 1457cfe00, the same shape as 0x3FBA; no call site; sorts before _ITEMDATABASE_GET_AWARD_UNLOCK_FLAG_COUNT"
}
```
