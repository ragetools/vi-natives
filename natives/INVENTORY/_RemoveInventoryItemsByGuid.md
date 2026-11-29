---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _REMOVE_INVENTORY_ITEMS_BY_GUID

```c
// 0x462AB879AFF3BBB1
int _REMOVE_INVENTORY_ITEMS_BY_GUID(int p0, Any* p1);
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
 "estimate_evidence": "confidence:low: (inventory id, &guid) -> int: the same inventory and guid resolution as 0x3785 but 142ee5710(inventory+400, &result, item) without the reason, else falls back to the owner ped (+0x130, 1407ba8d0 -> 14399c030); one caller, wrapper identical to 0xD751's"
}
```
