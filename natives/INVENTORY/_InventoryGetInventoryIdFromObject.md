---
ns: INVENTORY
confidence: rage.tools exe-behaviour
---
## _INVENTORY_GET_INVENTORY_ID_FROM_OBJECT

```c
// 0x406BB357E4B54984
int _INVENTORY_GET_INVENTORY_ID_FROM_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A270",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(object) -> inventoryId: 1420a0d90 resolves the object (14133bbd0), component 1416a4650(+0x9c), +0x10 vfunc +8 returns the id, else -1; shared.cs pairs it with _INVENTORY_GET_INVENTORY_ID_FROM_PED / _FROM_VEHICLE by entity type; sorts between INVENTORY_GET_GUID_FROM_ITEMID and _FROM_PED"
}
```
