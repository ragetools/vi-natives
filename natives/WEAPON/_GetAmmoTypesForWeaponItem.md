---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_AMMO_TYPES_FOR_WEAPON_ITEM

```c
// 0xCAFAF0FE05C5742D
BOOL _GET_AMMO_TYPES_FOR_WEAPON_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A81DB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_AMMO_TYPES_FOR_WEAPON_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &int[] out) -> bool: finds the hash in the item table DAT_14aae38b8 (+0x20 key, +0x19 valid), takes +0x28 -> 141899950 and copies the hashes (+0x28 -> +0x20) of its +0x110/+0x118 list, the ammo list shape 0xE779 indexes; a shared script uses out[0] as the ammo to give; 0x0333 is the same over table DAT_14a922f88"
}
```
