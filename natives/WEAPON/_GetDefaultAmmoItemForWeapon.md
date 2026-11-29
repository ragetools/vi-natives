---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_DEFAULT_AMMO_ITEM_FOR_WEAPON

```c
// 0x2E5B68EBD9A750A6
unsigned int _GET_DEFAULT_AMMO_ITEM_FOR_WEAPON(int p0);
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
 "estimate_evidence": "confidence:low: (weaponHash) -> item key: definition from table DAT_14a922fc0 (140081790) field +0x70; scripts store it beside the weapon hash and test _ITEMDATABASE_IS_KEY_VALID on it; whether the item is the ammo or the weapon's own item is not shown; must sort before 0x70CEED7D1368EFE5"
}
```
