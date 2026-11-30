---
ns: INVENTORY
aliases: ["_GET_REQUIRED_ITEMS_FOR_PATHSET_LEVEL"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ROLE_ITEMS_IN_INVENTORY

```c
// 0xB5861D31A27F7772
BOOL _GET_ROLE_ITEMS_IN_INVENTORY(int inventory, int slot, int role, int count, Any* items);
```

## Parameters
* **inventory**:
* **slot**:
* **role**:
* **count**:
* **items**:

## Return value

## Research
```json
{
 "rva": "0x03E87610",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Inventory lookup plus item-role lookup; gathers matching items into a script array. Shares helpers with inventory item-count natives. | third blind reading agrees: _GET_REQUIRED_ITEMS_FOR_ROLE_FROM_INVENTORY"
}
```
