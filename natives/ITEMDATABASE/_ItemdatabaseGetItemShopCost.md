---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_SET_ENTRY"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SHOP_COST

```c
// 0xD69755B93B2427DE
BOOL _ITEMDATABASE_GET_ITEM_SHOP_COST(Hash p0, int p1, Any p2, int p3, int p4, int p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E8DA70",
 "calls": 35,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SHOP_COST",
 "estimate_confidence": "low",
 "estimate_evidence": "Shares 141906b90 with _GET_ACQUIRE_COST, fills a cost struct 0xC66227DC; scripts loop i < _GET_ACQUIRE_COSTS_COUNT(item) calling it with (0,1,0) and pick the entry named cost_shop_default."
}
```
