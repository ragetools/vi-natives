---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _GET_AMMO_TYPES_FOR_WEAPON_TYPE

```c
// 0x0333B71EC5ECD7C7
BOOL _GET_AMMO_TYPES_FOR_WEAPON_TYPE(Hash weaponHash, Any* outAmmoTypes);
```

## Parameters
* **weaponHash**:
* **outAmmoTypes**:

## Return value

## Research
```json
{
 "rva": "0x04A81E10",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Same lookup and ammo-list copy as 0xCAFA over the table DAT_14a922f88, filtering entries through the weapon info (shared with _GET_DEFAULT_AMMO_TYPE_FOR_WEAPON); shared.cs uses it as the else branch of 0xCAFA. | blind second reading: _GET_AMMO_TYPES_OF_WEAPON_ITEM"
}
```
