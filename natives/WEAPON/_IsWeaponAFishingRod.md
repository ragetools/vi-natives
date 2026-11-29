---
ns: WEAPON
aliases: ["_IS_WEAPON_A_CAMERA"]
confidence: rage.tools exe-behaviour
---
## _IS_WEAPON_A_FISHING_ROD

```c
// 0x1BBEF7CF5A536B85
BOOL _IS_WEAPON_A_FISHING_ROD(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8ADD0",
 "calls": 46,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "the handler tests weapon info flag bit 0x9c of the weapon item (1450e1330, bitset at item+0x74); the GTA VI parser schema names bit 0x9c of CWeaponInfoFlags__Flags IsFishingRod; siblings Gun=4 (IS_WEAPON_A_GUN), Silenced=2, Binoculars=0xcb, Knife=0xd9 confirm the bit-to-flag reading"
}
```
