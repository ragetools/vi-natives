---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_VEHICLE_CHILD_MOD_ITEMS

```c
// 0xA10B60B3B7652E54
BOOL _GET_VEHICLE_CHILD_MOD_ITEMS(int modItem, Any* outItems);
```

## Parameters
* **modItem**:
* **outItems**:

## Return value

## Research
```json
{
 "rva": "0x04A86220",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Mod table DAT_14ab83eb8, enabled +0x19, mod info list (1432eb440) copied into script array, true on success; scripts chain it item->list[0]->list[0] and compare with a wanted item. | third blind reading agrees: _GET_VEHICLE_CHILD_ITEMS"
}
```
