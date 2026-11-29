---
ns: WEAPON
confidence: rage.tools estimate low
---
## _DOES_WEAPON_ITEM_HAVE_ANY_CATEGORY

```c
// 0xC1250C5A07910E4B
BOOL _DOES_WEAPON_ITEM_HAVE_ANY_CATEGORY(int p0, Any* p1, int p2);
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
 "estimate_evidence": "confidence:low: (inventory id, item key, int flags) -> bool: finds the inventory in DAT_14a922bd8 and the item by key (1410ff7b0 -> 140c59a70), then 144ab6600 tests the item: flag 1 tag 0x18, flag 2 tag 4 or hash 0x6FB18363, flag 4 hash 0x5AF0AE77; scripts pass 4 and 2 near GET_WEAPONTYPE_GROUP; pair of 0x053D, which tests the weapon info instead"
}
```
