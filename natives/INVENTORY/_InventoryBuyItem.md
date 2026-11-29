---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_BUY_ITEM

```c
// 0x01E80CB455F4D57A
int _INVENTORY_BUY_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89BE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_BUY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, request object type 0xDB10A670F91146AD) -> int result: 143eabec0 143ea20c0 convert, executor 142ed5d60; same transaction family; which one is not shown"
}
```
