---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _APPLY_INVENTORY_ITEM_TO_PED

```c
// 0x33E80177B03DA5B6
BOOL _APPLY_INVENTORY_ITEM_TO_PED(Entity p0, Any p1, int p2, BOOL p3);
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
 "rva": "0x03E82A30",
 "calls": 18,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "INVENTORY::_APPLY_INVENTORY_ITEM_TO_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, 12-byte item key, bool) -> bool: FUN_1419e4e60(ped, key, 2-bool, ...) then updates the ped appearance list through FUN_1412e8b80 / FUN_1428556b0; scripts pass struct fields of saved outfits and perschar peds; after 0xCB93"
}
```
