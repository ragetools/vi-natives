---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_VEHICLE_MOD_CATEGORY_FROM_ITEM

```c
// 0x40A1B1F0CA052032
int _GET_VEHICLE_MOD_CATEGORY_FROM_ITEM(int modItem);
```

## Parameters
* **modItem**:

## Return value

## Research
```json
{
 "rva": "0x04A86B80",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Mod table DAT_14ab83eb8, enabled +0x19, info +0x18 value, -1 when missing; the caller loops over an item list and picks the first whose result passes a check. | third blind reading agrees: _GET_VEHICLE_MOD_CATEGORY_FROM_ITEM"
}
```
