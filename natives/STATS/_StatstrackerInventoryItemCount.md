---
ns: STATS
aliases: ["_STATS_SERVICE_POST_PED_ITEMS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _STATSTRACKER_INVENTORY_ITEM_COUNT

```c
// 0xC4388B49EE7538BA
void _STATSTRACKER_INVENTORY_ITEM_COUNT(int itemId);
```

## Parameters
* **itemId**:

## Research
```json
{
 "rva": "0x04464CC0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "14447beb0 walks the local player's inventory, counts entries whose item id equals the argument (split by a +0x80 flag) and posts both counts via 143328150/190. Caller passes a local id or 0. | adjudicated (new)"
}
```
