---
ns: INVENTORY
aliases: ["_INVENTORY_COMMIT_CHILD_QUERY"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_APPLY_ITEM_COLLECTION

```c
// 0x0F6ED769F4BE5742
int _INVENTORY_APPLY_ITEM_COLLECTION(int collectionIndex);
```

## Parameters
* **collectionIndex**:

## Return value

## Research
```json
{
 "rva": "0x03E896A0",
 "calls": 47,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "index<15 into the item-collection slot table 0x1498f7370 (same table as 0x9BD7/0x3F09); if the object's +0x16c is set runs the shared transfer executor (also used by _INVENTORY_TRANSFER_ITEM/_SWAP) and returns its result, else deletes; slot cleared. Scripts call it when 0x3F09 is 0 | blind second reading: _INVENTORY_CLOSE_ITEM_COLLECTION"
}
```
