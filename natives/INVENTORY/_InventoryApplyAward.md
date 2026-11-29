---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_APPLY_AWARD

```c
// 0x805257DB900F3DE4
int _INVENTORY_APPLY_AWARD(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89760",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_APPLY_AWARD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, request object type 0x00447D103C1B7C54) -> int result: 143eadf70 typed request with vtable 0x14655d160, 143ea2210 convert, executor 142ed5180; called after validator 0xDB7F returned 0, near _ITEMDATABASE_GET_PRIORITY_ACCESS_AWARD and ITEMDATABASE_IS_BUYABLE_AWARD_VALID"
}
```
