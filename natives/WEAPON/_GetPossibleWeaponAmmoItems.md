---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_POSSIBLE_WEAPON_AMMO_ITEMS

```c
// 0x790B3ACEB11C5D0E
void _GET_POSSIBLE_WEAPON_AMMO_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A856F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "WEAPON::_GET_POSSIBLE_WEAPON_AMMO_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon hash, &array) -> 144aadf40: items of table DAT_14aae38b8 whose +0x28 parent item has hash == weapon, their +0x20 hashes into an array; shared.cs takes the min of 0xA5B2(ped, item) (handler just before GET_MAX_AMMO_IN_CLIP) and tops ammo up with SET_PED_AMMO_BY_TYPE; \"ammo items\" is a guess"
}
```
