---
ns: INVENTORY
aliases: ["INVENTORY_SORT_ITEM_COLLECTION"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_SET_TRANSFER_CALLBACK

```c
// 0x7974A009B6EC32E0
void _INVENTORY_SET_TRANSFER_CALLBACK(Any* transferId, Any* callback);
```

## Parameters
* **transferId**:
* **callback**:

## Research
```json
{
 "rva": "0x03E8B410",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(&InventoryTransferId, delegate): checks the transfer (shared with _INVENTORY_TRANSFER_ITEM) then takes a TLS-pool reference on the delegate and registers it; scripts keep Dictionary<InventoryTransferId, Delegate> | blind second reading: _INVENTORY_SET_TRANSFER_CALLBACK"
}
```
