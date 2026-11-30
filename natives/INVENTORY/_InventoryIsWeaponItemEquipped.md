---
ns: INVENTORY
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_IS_WEAPON_ITEM_EQUIPPED

```c
// 0xDF7F8024FCA558F1
BOOL _INVENTORY_IS_WEAPON_ITEM_EQUIPPED(int inventoryId, Any* guid);
```

## Parameters
* **inventoryId**:
* **guid**:

## Return value

## Research
```json
{
 "rva": "0x03E8AD50",
 "calls": 75,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(inventoryId, &guid): item by guid (inventory+0x10 lookup), item type 0x4DD307D3 required, then 1404e2e40 walks the parent chain (shared with REQUEST_WEAPON_HIGH_DETAIL_MODEL); scripts skip fishing rods when true | blind second reading: _INVENTORY_IS_WEAPON_ITEM"
}
```
