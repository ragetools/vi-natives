---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_ALL_ITEMS_WITH_KEY

```c
// 0x8494376A48A2BF5C
Any _INVENTORY_GET_ALL_ITEMS_WITH_KEY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89F00",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_ALL_ITEMS_WITH_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, key) -> script array: 143ea85f0 inventory, 14544f0a0 item, vfunc +0x90, creates a per-thread script array (+0x248 map, 140c275f0) and fills a record per item with ~17 field getters; used when 0xBEE0 says the key lacks tag 0xA9CC1A47, otherwise the script loops 0xE041 / 0x2234"
}
```
