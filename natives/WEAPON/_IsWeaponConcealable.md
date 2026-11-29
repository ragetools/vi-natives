---
ns: WEAPON
confidence: rage.tools exe-behaviour
---
## _IS_WEAPON_CONCEALABLE

```c
// 0x86E1DE5EAF482B6F
BOOL _IS_WEAPON_CONCEALABLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B070",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "the handler tests weapon info flag bit 0xda of the weapon item (1450e1330, bitset at item+0x74); the GTA VI parser schema names bit 0xda of CWeaponInfoFlags__Flags Concealable (hash 0xC67CDB1D = joaat of the name); siblings Gun=4 (IS_WEAPON_A_GUN), Silenced=2, Binoculars=0xcb, Knife=0xd9 confirm the bit-to-flag reading"
}
```
