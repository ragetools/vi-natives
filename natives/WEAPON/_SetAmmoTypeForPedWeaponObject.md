---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _SET_AMMO_TYPE_FOR_PED_WEAPON_OBJECT

```c
// 0x1EEE791FC7DFAD5E
void _SET_AMMO_TYPE_FOR_PED_WEAPON_OBJECT(Entity p0, Entity p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8E250",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(ped, weapon object, ammoHash) -> ped components 1450ab0d0 (inventory), 1451cada0 (0x2004b), 1450e1520; object weapon component (14133bbd0 -> 144eaa5a0), item 140c59a70, ammo index 1432efaa0(hash) -> 1425647d0 assigns it; called (PLAYER_PED_ID, placed rifle, 0x4C98087B ammo_sniper) before 0xDE70/0x2EC7 zero its ammo; sorts SET_AMMO_IN_CLIP < x < _SET_AMMO_TYPE_FOR_PED_WEAPON ('_' below end)"
}
```
