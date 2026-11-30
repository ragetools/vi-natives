---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_HAS_AMMO_FOR_WEAPON_GUID

```c
// 0xD1850149DD0BAE01
BOOL _GET_PED_HAS_AMMO_FOR_WEAPON_GUID(Ped p0, Any* weaponGuid);
```

## Parameters
* **p0**:
* **weaponGuid**:

## Return value

## Research
```json
{
 "rva": "0x04A85090",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "ped inventory 1450ab0d0, reads the guid, finds the weapon item and runs the check shared with _GET_HAS_PED_GOT_WEAPON (141614b50, ammo/max-ammo path); scripts gate on it; exact noun guessed | third blind reading agrees: _GET_PED_HAS_WEAPON_GUID"
}
```
