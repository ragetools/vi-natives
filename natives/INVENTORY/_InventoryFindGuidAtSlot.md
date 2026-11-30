---
ns: INVENTORY
aliases: ["_INVENTORY_GET_BASE_CONTAINER_GUID"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _INVENTORY_FIND_GUID_AT_SLOT

```c
// 0x1CBF7518D855D957
BOOL _INVENTORY_FIND_GUID_AT_SLOT(int inventoryId, int slot, Any* outGuid);
```

## Parameters
* **inventoryId**:
* **slot**:
* **outGuid**:

## Return value

## Research
```json
{
 "rva": "0x03E89E30",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "inventory 140b44d50; slot < 13 selects the item pointer at inventory+0x70+slot*8 and copies its 16-byte guid (+0x20/+0x28) to the out pointer, true if present. Scripts pass slot 4 after GET_INVENTORY_IS_VALID; 'equipped' unproven | adjudicated (new)"
}
```
