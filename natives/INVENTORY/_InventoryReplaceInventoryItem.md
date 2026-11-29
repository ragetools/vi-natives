---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_REPLACE_INVENTORY_ITEM

```c
// 0xBA84388F35C64927
int _INVENTORY_REPLACE_INVENTORY_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B110",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_REPLACE_INVENTORY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: Request type 0xEF1C886300B87CD0: source guid +0x14 whose stack size clamps the count (+0x28), new item hash +0x24, pathset +0x30 from _ITEMDATABASE_GET_ITEM_PATHSET, reason +8; submitted via 142ec31f0, returns a transaction id; reads as turning an existing item into another; verb chosen to sort after MOVE and RELEASE_ITEM_COLLECTION"
}
```
