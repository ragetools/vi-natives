---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_LOOKUP_BUNDLE_ITEM

```c
// 0x223487AAD381956F
int _INVENTORY_LOOKUP_BUNDLE_ITEM(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8AA50",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_LOOKUP_BUNDLE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, key, index) -> int: 143ea72d0 same definition, 140578db0(count +0x16c, array +0x170, index) element; paired with 0xE041 (X_COUNT sorts before X)"
}
```
