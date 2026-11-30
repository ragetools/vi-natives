---
ns: INVENTORY
aliases: ["_INVENTORY_SET_TRANSACTION_CALLBACK"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_SET_ITEM_CHANGED_CALLBACK

```c
// 0xCF585BE8C3E5AD49
BOOL _INVENTORY_SET_ITEM_CHANGED_CALLBACK(int inventory, int item, Any* callback);
```

## Parameters
* **inventory**:
* **item**:
* **callback**:

## Return value

## Research
```json
{
 "rva": "0x03E8B1D0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Looks up the inventory, reaches the transfer-item helper and allocates a handle; script passes a delegate and keeps it in a per-key dictionary | third blind reading agrees: _INVENTORY_SET_ITEM_CHANGED_CALLBACK"
}
```
