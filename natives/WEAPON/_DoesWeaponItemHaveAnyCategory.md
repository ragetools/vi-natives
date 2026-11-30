---
ns: WEAPON
confidence: rage.tools estimate low
---
## _DOES_WEAPON_ITEM_HAVE_ANY_CATEGORY

```c
// 0xC1250C5A07910E4B
BOOL _DOES_WEAPON_ITEM_HAVE_ANY_CATEGORY(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A81260",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_DOES_WEAPON_ITEM_HAVE_ANY_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the inventory by id in DAT_14a922bd8, the item by guid (1410ff7b0 -> 140c59a70), then 144ab6600 tests the item against category flags (2, 4); moneykidnap loops items until one passes flag 4 before SET_CURRENT_PED_WEAPON."
}
```
