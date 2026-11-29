---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_TRY_GET_ITEMS_BY_PATHSET

```c
// 0x3804B0766C7C3C45
BOOL _INVENTORY_TRY_GET_ITEMS_BY_PATHSET(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8B730",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_TRY_GET_ITEMS_BY_PATHSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: Same signature and script use as 0x516A (the flag-off branch), result callback via 142eb7360"
}
```
