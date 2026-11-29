---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_GET_INVENTORY_IS_VALID

```c
// 0x966C9177B27F5C85
BOOL _INVENTORY_GET_INVENTORY_IS_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A450",
 "calls": 92,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(inventoryId) -> bool: 1420a0d00 rejects -1 and 0, then 140b44d50(DAT_14a922bd8, id) != null; scripts gate every _INVENTORY_GET_INVENTORY_ID_FROM_PED result with it; the bracket forces INVENTORY_GET_INVENTORY_ before ...ITEM"
}
```
