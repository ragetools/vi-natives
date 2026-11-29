---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_APPLY_ITEMS

```c
// 0x33A0BCDC3D828DE9
int _INVENTORY_APPLY_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E899A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_APPLY_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, request object type 0x9B813A27962797A4) -> int result: 143eadbd0 143ea3e20 convert, executor 142ed1540; validator 0xDB7F first; same family as 0x8052"
}
```
