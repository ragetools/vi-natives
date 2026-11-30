---
ns: INVENTORY
aliases: ["_INVENTORY_APPLY_ITEM_REQUEST"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_COMMIT_ITEM_REQUEST

```c
// 0xC9EDCC5CD8AED9FD
int _INVENTORY_COMMIT_ITEM_REQUEST(int inventoryId, Any* request);
```

## Parameters
* **inventoryId**:
* **request**:

## Return value

## Research
```json
{
 "rva": "0x03E898E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "inventory transaction: request type 0x69A0A6591F2F2000 converted by 143ea2930 into the 0x14655d0f0 request, validated, executor 142ed1540 (shared with 0x33A0) returns the result the script stores; noun guessed | blind second reading: _INVENTORY_COMMIT_ITEM_REPLACE"
}
```
