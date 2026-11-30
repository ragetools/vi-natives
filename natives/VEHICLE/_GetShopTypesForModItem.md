---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SHOP_TYPES_FOR_MOD_ITEM

```c
// 0xEDF4BCCE7422ED10
void _GET_SHOP_TYPES_FOR_MOD_ITEM(int modItem, Any* outTypes);
```

## Parameters
* **modItem**:
* **outTypes**:

## Research
```json
{
 "rva": "0x04A85CC0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Mod item looked up in table DAT_14ab83eb8; info +0x40 is a 44-bit set whose set indices are pushed into the script array. Twin of E9DB (vehicle item). shared.cs feeds the list to a nearest-location helper. | third blind reading agrees: _GET_SHOP_TYPES_FOR_VEHICLE_ITEM"
}
```
