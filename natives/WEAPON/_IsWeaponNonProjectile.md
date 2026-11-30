---
ns: WEAPON
aliases: ["_IS_WEAPON_OFFENSIVE_MELEE"]
confidence: rage.tools estimate low
---
## _IS_WEAPON_NON_PROJECTILE

```c
// 0xFE84299D7CB33EB1
BOOL _IS_WEAPON_NON_PROJECTILE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B3D0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_NON_PROJECTILE",
 "estimate_confidence": "low",
 "estimate_evidence": "Weapon info +0x110 first attack ->+0x10 ->+0x1c == 2 and not the harmless flag info+0x362 bit 0x20; scripts use it when IS_WEAPON_MELEE_WEAPON is false and with IS_WEAPON_A_GUN/0xD1DA as 'armed'."
}
```
