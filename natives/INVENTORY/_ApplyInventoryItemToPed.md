---
ns: INVENTORY
confidence: rage.tools exe-ghidra-adjudicated
---
## _APPLY_INVENTORY_ITEM_TO_PED

```c
// 0x33E80177B03DA5B6
BOOL _APPLY_INVENTORY_ITEM_TO_PED(Ped p0, Any itemKey, int itemKeyFlags, BOOL p3);
```

## Parameters
* **p0**:
* **itemKey**:
* **itemKeyFlags**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E82A30",
 "calls": 18,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Validates the 12-byte item key, resolves the ped, calls the _ADD_INVENTORY_ITEM_TO_PED core with mode 2-p3, then updates the perschar outfit (_SET_PERSCHAR_OUTFIT helpers); scripts pass non-player peds and a stored item. | adjudicated (A)"
}
```
