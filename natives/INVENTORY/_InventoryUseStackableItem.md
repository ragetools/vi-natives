---
ns: INVENTORY
aliases: ["_INVENTORY_USE_ITEM"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_USE_STACKABLE_ITEM

```c
// 0x57630A15EAAA0AC4
int _INVENTORY_USE_STACKABLE_ITEM(int inventoryId, Any* request);
```

## Parameters
* **inventoryId**:
* **request**:

## Return value

## Research
```json
{
 "rva": "0x03E8B8B0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "request object typed 0x5C1D1191FBC36CF7 (item +0x14, guid, quantity clamped to the stack), validated then submitted (shared with _INVENTORY_TRANSFER_ITEM); returns a transaction id; sorts after _INVENTORY_USE_MISSION_INVENTORY | blind second reading: _INVENTORY_USE_SLOT_ITEM"
}
```
