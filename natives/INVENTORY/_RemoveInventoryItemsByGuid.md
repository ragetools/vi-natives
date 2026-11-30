---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _REMOVE_INVENTORY_ITEMS_BY_GUID

```c
// 0x462AB879AFF3BBB1
int _REMOVE_INVENTORY_ITEMS_BY_GUID(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8C000",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_REMOVE_INVENTORY_ITEMS_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Same inventory/guid resolution as 0x3785 but calls 142ee5710(inv+400,&out,item) without a reason; falls back to owner ped; single shared.cs wrapper identical to 0xD751's; verb and noun guessed."
}
```
