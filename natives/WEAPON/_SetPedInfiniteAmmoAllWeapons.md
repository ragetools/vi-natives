---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_INFINITE_AMMO_ALL_WEAPONS

```c
// 0xB97496400434A90C
void _SET_PED_INFINITE_AMMO_ALL_WEAPONS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90BD0",
 "calls": 180,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, bool) -> ped inventory (FUN_1404dd470)+400 -> FUN_141db4130 writes the obfuscated flag byte +0x2BC; SET_PED_INFINITE_AMMO (0x293DE5FCF74F740B) calls the same FUN_141db4130 for its all-weapons case; scripts top ammo up to the max clip then call X(ped,1), and cleanup calls X(ped,0) beside _SET_PED_INFINITE_AMMO_CLIP; sorts before SET_PED_INFINITE_AMMO_CLIP"
}
```
