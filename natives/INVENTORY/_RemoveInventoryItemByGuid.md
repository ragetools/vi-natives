---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _REMOVE_INVENTORY_ITEM_BY_GUID

```c
// 0x3785B81DE362C478
int _REMOVE_INVENTORY_ITEM_BY_GUID(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8BFA0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_REMOVE_INVENTORY_ITEM_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Inventory id + guid resolved as in 0xD751, then the _REMOVE_PED_WEAPONS_OF_TYPE remover (inv+400,&out,item,0x8F86DE4F), returns out; scripts call it on launcher items and per-character weapon guids."
}
```
