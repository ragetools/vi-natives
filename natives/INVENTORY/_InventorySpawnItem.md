---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_SPAWN_ITEM

```c
// 0xC18C6FA3D796192A
int _INVENTORY_SPAWN_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B4D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_SPAWN_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: Request type 0x23D1470118D0F6AD (item key +0x14 that ITEMDATABASE_FILLOUT_ITEM_BY_NAME must report as category 0x52C1A636, count +0x18 > 0, reason +8), submitted via 142ed4920, returns a transaction id: adds an item by key with no guid; verb chosen to sort between SET_ and _INVENTORY_SWAP_INVENTORY_ITEM"
}
```
