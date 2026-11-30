---
ns: INVENTORY
aliases: ["_INVENTORY_BUY_ITEM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_CREATE_ITEM_COLLECTION_BY_REQUEST

```c
// 0x01E80CB455F4D57A
int _INVENTORY_CREATE_ITEM_COLLECTION_BY_REQUEST(int inventory, Any* request);
```

## Parameters
* **inventory**:
* **request**:

## Return value

## Research
```json
{
 "rva": "0x03E89BE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Takes a typed request struct and calls the same create-collection routine as CREATE_ITEM_COLLECTION_BY_SLOT, returning the collection handle (or default on failure). | third blind reading agrees: _INVENTORY_CREATE_INVENTORY_ITEM"
}
```
