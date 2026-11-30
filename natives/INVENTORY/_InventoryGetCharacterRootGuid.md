---
ns: INVENTORY
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_GET_CHARACTER_ROOT_GUID

```c
// 0x3A4F8A203A40DC55
void _INVENTORY_GET_CHARACTER_ROOT_GUID(int inventoryId, Any* outGuid);
```

## Parameters
* **inventoryId**:
* **outGuid**:

## Research
```json
{
 "rva": "0x03E8A080",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "inventory 140b44d50, entry inventory+0x70+8*byte 0x1498f78b4 (a fixed slot index), copies its guid (+0x20/+0x28) to the out pointer; shared wrapper returns it or the null guid Global_98 | blind second reading: _INVENTORY_GET_CHARACTER_ROOT_GUID"
}
```
