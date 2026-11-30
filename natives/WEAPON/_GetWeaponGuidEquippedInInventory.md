---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_WEAPON_GUID_EQUIPPED_IN_INVENTORY

```c
// 0xC09B62A1DA9B69FB
void _GET_WEAPON_GUID_EQUIPPED_IN_INVENTORY(int inventoryId, Any* outGuid);
```

## Parameters
* **inventoryId**:
* **outGuid**:

## Research
```json
{
 "rva": "0x04A87AD0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Inventory map DAT_14a922bd8 record +400 -> 140d52800 current weapon GUID copied to the out pointer; scripts compare it with stored GUIDs and _GET_WEAPONTYPE_OF_PED_WEAPON_GUID results. | third blind reading agrees: _GET_WEAPON_GUID_EQUIPPED_IN_INVENTORY"
}
```
