---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_DEFAULT_AMMO_ITEM_FOR_WEAPON

```c
// 0x2E5B68EBD9A750A6
Hash _GET_DEFAULT_AMMO_ITEM_FOR_WEAPON(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A82A90",
 "calls": 78,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_DEFAULT_AMMO_ITEM_FOR_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up the weapon info by hash (shared with _GET_DEFAULT_AMMO_TYPE_FOR_WEAPON) and returns field +0x70. Scripts store it beside the weapon hash and test _ITEMDATABASE_IS_KEY_VALID on it."
}
```
