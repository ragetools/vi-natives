---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _ADD_INVENTORY_ITEM_TO_PED

```c
// 0xCB938A84ADA7AA53
Any _ADD_INVENTORY_ITEM_TO_PED(Entity p0, int p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E829C0",
 "calls": 28,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(CPed, item id (short, -1 rejected), int64, int) -> int64: FUN_143eb9110 resolves the ped, allocates a request id DAT_146c69948, FUN_141c17700 + FUN_1427782f0(ped, item) and refreshes the ped component (FUN_145ebef80); the last arg is a source line (38325, 32386, ...); scripts call it near _INVENTORY_GET_INVENTORY_ID_FROM_PED; in the run that ends at ARE_WITNESSES_ACTIVE"
}
```
