---
ns: WEAPON
aliases: ["_IS_DRIVEBY_WEAPON"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_DAMAGE_TYPE_NON_LETHAL

```c
// 0x15E60C8CAACBDB32
BOOL _IS_DAMAGE_TYPE_NON_LETHAL(int ammoType);
```

## Parameters
* **ammoType**:

## Return value

## Research
```json
{
 "rva": "0x04A88BF0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "item hash -> item table DAT_14a922fa0, record +0x10 -> +0x1c category in {5,14,15,16}; callers pass _GET_CURRENT_AMMO_TYPE_OF_WEAPON_OBJECT and test it with IS_WEAPON_A_GUN; meaning of the category is a guess | third blind reading agrees: _IS_DAMAGE_TYPE_OF_AMMO_NON_LETHAL"
}
```
