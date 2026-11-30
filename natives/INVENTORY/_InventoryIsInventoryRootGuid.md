---
ns: INVENTORY
aliases: ["_INVENTORY_LOOKUP_ALL_ITEMS_GUID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVENTORY_IS_INVENTORY_ROOT_GUID

```c
// 0xD3DDBD29249CD056
void _INVENTORY_IS_INVENTORY_ROOT_GUID(int inventoryId, Any* outGuid);
```

## Parameters
* **inventoryId**:
* **outGuid**:

## Research
```json
{
 "rva": "0x03E8A9A0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "copies the guid (+0x20/+0x28) of the first entry (+0x70) of the inventory's item table (+0x10); wrappers return it or test it against the null guid. The sort window forces an INVENTORY_IS_* name; the verb is a guess | third blind reading agrees: _INVENTORY_IS_INVENTORY_ROOT_GUID"
}
```
