---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_LOOKUP_ALL_ITEMS_GUID

```c
// 0xD3DDBD29249CD056
void _INVENTORY_LOOKUP_ALL_ITEMS_GUID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8A9A0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "INVENTORY::_INVENTORY_LOOKUP_ALL_ITEMS_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, &guid) void: 143ea73c0 inventory items +0x10, its +0x70 entry, Guid +0x20/+0x28 copied out; used before INVENTORY_GET_INVENTORY_ITEM; noun guessed; must sort after INVENTORY_IS_INVENTORY_ITEM_EQUIPPED"
}
```
