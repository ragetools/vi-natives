---
ns: WEAPON
confidence: rage.tools exe-behaviour
---
## _IS_WEAPON_HEAVY

```c
// 0xC0BFA362BBC41735
BOOL _IS_WEAPON_HEAVY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B130",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "the handler tests weapon info flag bit 0x9 of the weapon item (1450e1330, bitset at item+0x74); the GTA VI parser schema names bit 0x9 of CWeaponInfoFlags__Flags Heavy; siblings Gun=4 (IS_WEAPON_A_GUN), Silenced=2, Binoculars=0xcb, Knife=0xd9 confirm the bit-to-flag reading"
}
```
