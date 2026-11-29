---
ns: WEAPON
confidence: rage.tools estimate low
---
## _WEAPON_GET_OBJECT_FROM_INVENTORY_ITEM

```c
// 0x6C2584EC05513F56
Entity _WEAPON_GET_OBJECT_FROM_INVENTORY_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E93070",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "WEAPON::_WEAPON_GET_OBJECT_FROM_INVENTORY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, item guid*) -> entity: 140b44d50(DAT_14a922bd8, id) record +0x130 is the owner ped, its component map +0x58 is searched for the item guid, else objects whose +0x2010 guid matches are scanned; returns a handle (1402a6520); the id comes from _INVENTORY_GET_INVENTORY_ID_FROM_PED; sorts after _UPDATE_OUTFIT_COLLECTION_ITEM and before 0xB5AD; the WEAPON word is not proven"
}
```
