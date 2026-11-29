---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_INFINITE_AMMO_ALL_WEAPONS

```c
// 0xBA8D5AFA8221D032
BOOL _GET_PED_INFINITE_AMMO_ALL_WEAPONS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A851E0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> inventory 1450ab0d0 +0x190 -> 1414f2070 decodes the rotated flag at +0x2BC/+0x2BD that 141db4130 writes; 141db4130 is what _SET_PED_INFINITE_AMMO_ALL_WEAPONS calls and what SET_PED_INFINITE_AMMO calls for a weapon flagged +0x208; _ALL sorts before _CLIP"
}
```
