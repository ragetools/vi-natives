---
ns: INVENTORY
aliases: ["_INVENTORY_APPLY_ITEM_CHANGE"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_COMMIT_ITEM_CHANGE

```c
// 0xFE42D314AE5BFD32
int _INVENTORY_COMMIT_ITEM_CHANGE(int inventoryId, Any* request);
```

## Parameters
* **inventoryId**:
* **request**:

## Return value

## Research
```json
{
 "rva": "0x03E89820",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "inventory transaction: request type 0xF6D4FCB9B1A6F05F converted by 143ea2490 into the large request (vtable 0x14655d0f0), validated, executor 142ed4910 (reaches the transfer path) returns result; one of a family of request natives, noun guessed | blind second reading: _INVENTORY_COMMIT_ITEM_REMOVE"
}
```
