---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_DAMAGE_PROFILE

```c
// 0xC1ADE66288E969C9
void _SET_PED_DAMAGE_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD8730",
 "calls": 70,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,hash): component 0x15 (FUN_145049640, made on demand) ->+0x20 config; FUN_144bbd170 stores the hash at +0xd10 and its definition from registry DAT_14a9b1a80 (FUN_140c80700) at +0xd18; literals joaat standard_ped_damage 0xE20F9B90 and boss_ped_damage 0xBC092AE7; sorts after _SET_PED_DAMAGE_CLEANLINESS"
}
```
