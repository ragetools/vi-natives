---
ns: WEAPON
aliases: ["_IS_WEAPON_KIT"]
confidence: rage.tools exe-behaviour
---
## _IS_WEAPON_NON_LETHAL

```c
// 0x57AB07049545284F
BOOL _IS_WEAPON_NON_LETHAL(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B370",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "the handler tests weapon info flag bit 0x2d of the weapon item (1450e1330, bitset at item+0x74); the GTA VI parser schema names bit 0x2d of CWeaponInfoFlags__Flags NonLethal; siblings Gun=4 (IS_WEAPON_A_GUN), Silenced=2, Binoculars=0xcb, Knife=0xd9 confirm the bit-to-flag reading"
}
```
