---
ns: INVENTORY
aliases: ["_INVENTORY_QUERY_ITEMS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_LOOKUP_ITEMS_ASYNC

```c
// 0xEEE1A7927BDBDDFD
Any _INVENTORY_LOOKUP_ITEMS_ASYNC(int inventoryId, Any items, BOOL p2, BOOL p3, Any p4, int resultType);
```

## Parameters
* **inventoryId**:
* **items**:
* **p2**:
* **p3**:
* **p4**:
* **resultType**:

## Return value

## Research
```json
{
 "rva": "0x03E8AF20",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(inventory, array of item refs typed 0x51708A42F7055B80, bool, bool, i64, type handle) -> async handle: 143ea6750 resolves each guid in the inventory and builds a result; script awaits it and tests count > 0 | third blind reading agrees: _INVENTORY_LOOKUP_ITEMS_ASYNC"
}
```
