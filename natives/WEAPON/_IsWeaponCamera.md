---
ns: WEAPON
aliases: ["_IS_WEAPON_GADGET"]
confidence: rage.tools exe-behaviour
---
## _IS_WEAPON_CAMERA

```c
// 0x23E46AC6F4B2895F
BOOL _IS_WEAPON_CAMERA(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B010",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "the handler tests weapon info flag bit 0xc9 of the weapon item (1450e1330, bitset at item+0x74); the GTA VI parser schema names bit 0xc9 of CWeaponInfoFlags__Flags Camera; siblings Gun=4 (IS_WEAPON_A_GUN), Silenced=2, Binoculars=0xcb, Knife=0xd9 confirm the bit-to-flag reading"
}
```
