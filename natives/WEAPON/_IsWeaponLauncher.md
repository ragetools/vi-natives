---
ns: WEAPON
confidence: rage.tools exe-behaviour
---
## _IS_WEAPON_LAUNCHER

```c
// 0xC6F47CEF4B193234
BOOL _IS_WEAPON_LAUNCHER(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B1F0",
 "calls": 67,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(weaponHash)->bool: 14213ba80 -> 140fa3040(hash,0x992827F7), the weapon-group test IS_WEAPON_PISTOL/RIFLE/SHOTGUN/MELEE use with GROUP_PISTOL/GROUP_RIFLE/...; 0x992827F7 = joaat(\"GROUP_LAUNCHER\") (computed); sorts KNIFE < LAUNCHER < MELEE_WEAPON"
}
```
