---
ns: INVENTORY
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_VALIDATE_ITEM_LIST

```c
// 0xDB7F6CAE1493F80E
int _INVENTORY_VALIDATE_ITEM_LIST(int inventoryId, Any items);
```

## Parameters
* **inventoryId**:
* **items**:

## Return value

## Research
```json
{
 "rva": "0x03E8B970",
 "calls": 75,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(inventory, array) -> result code: 0x956464B4 with no inventory, 0x056DF61F with no array, 0 when every element passes 143ea0790; scripts proceed (0xDBEA) only on 0 | blind second reading: _INVENTORY_VALIDATE_ITEM_GUIDS"
}
```
