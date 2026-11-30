---
ns: WEAPON
aliases: ["_GET_POSSIBLE_WEAPON_AMMO_ITEMS"]
confidence: rage.tools estimate low
---
## _GET_PREDEFINED_WEAPON_AMMO_ITEMS

```c
// 0x790B3ACEB11C5D0E
void _GET_PREDEFINED_WEAPON_AMMO_ITEMS(int p0, Any p1);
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
 "estimate": "WEAPON::_GET_PREDEFINED_WEAPON_AMMO_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "collects the +0x20 hashes of items in table DAT_14aae38b8 whose +0x28 parent item hash equals the weapon into the script array; shared.cs then takes the min max-ammo over them; noun guessed"
}
```
