---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_APPLY_ITEM_CHANGE

```c
// 0xFE42D314AE5BFD32
int _INVENTORY_APPLY_ITEM_CHANGE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89820",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_APPLY_ITEM_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, request object type 0xF6D4FCB9B1A6F05F) -> int result: 143eade30 vtable 0x14655d0f0, 143ea2490 convert, executor 142ed4910, cleanup 142ed1fc0; one transaction of the same family as 0x8052; which one is not shown"
}
```
