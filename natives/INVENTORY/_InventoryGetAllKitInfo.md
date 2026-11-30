---
ns: INVENTORY
aliases: ["_INVENTORY_GET_CHILD_QUERY_RESULTS"]
confidence: rage.tools estimate low
---
## _INVENTORY_GET_ALL_KIT_INFO

```c
// 0xB16211843394CBCF
BOOL _INVENTORY_GET_ALL_KIT_INFO(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E89F60",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_ALL_KIT_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "inventory+0x10 lookup by item id (same as INVENTORY_REMOVE_INVENTORY_ITEM_WITH_ITEMID), requires type +0xEC in 5..6, writes four ints (+4,+0xc,+0x2c count, vfunc+0x68 +8); scripts call it only after 0x370F(..)==5, loop over IncludedKit entries"
}
```
