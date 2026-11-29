---
ns: WEAPON
aliases: ["_GET_AMMO_IN_PED_WEAPON_FROM_GUID"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_AMMO_COUNT_FOR_PED_WEAPON_GUID

```c
// 0xDE0AE69BB7DC0EC5
int _GET_AMMO_COUNT_FOR_PED_WEAPON_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A81C40",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, weaponGuid) -> int: 1412e8440 reads the held weapon's ammo (144f3a1d0+0x1410 -> 1452da2d0(obj,-1)) or else the inventory item's ammo type (+0x78 -> +0x28 list +0x110) and its count in the ped ammo store (+0x190, 140d15860); RDR's GET_AMMO_IN_PED_WEAPON_FROM_GUID does this but would sort after 0x767F0AE99870FF7A, whose handler follows this one"
}
```
