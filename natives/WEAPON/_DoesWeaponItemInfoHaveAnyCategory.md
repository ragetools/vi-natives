---
ns: WEAPON
confidence: rage.tools estimate low
---
## _DOES_WEAPON_ITEM_INFO_HAVE_ANY_CATEGORY

```c
// 0x053DFCF9204C3328
BOOL _DOES_WEAPON_ITEM_INFO_HAVE_ANY_CATEGORY(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A812C0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_DOES_WEAPON_ITEM_INFO_HAVE_ANY_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, item key, int flags) -> bool: same inventory and item lookup as 0xC125, then 144aa9d50 on item+0x78 (weapon info): flag 1 weapon tag 1, flag 2 1401ea7b0, flag 4 weapon tag 0x22 (tag bitset 1450e1330); scripts pass 4 and 1 beside GET_WEAPONTYPE_GROUP and IS_WEAPON_A_GUN"
}
```
