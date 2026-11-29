---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_APPLY_ITEM_REQUEST

```c
// 0xC9EDCC5CD8AED9FD
int _INVENTORY_APPLY_ITEM_REQUEST(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E898E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_APPLY_ITEM_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, request object type 0x69A0A6591F2F2000) -> int result: 143eadcf0 143ea2930 convert, executor 142ed1540; caller builds a 12-byte request array and runs validator 0xDB7F first; same family as 0x8052"
}
```
