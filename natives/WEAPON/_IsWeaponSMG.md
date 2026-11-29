---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_WEAPON_S_M_G

```c
// 0xA3A19F618E10F58D
BOOL _IS_WEAPON_S_M_G(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B6D0",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(weaponHash)->bool: 144aa6730 -> 140fa3040(hash,0xC6E9A5C5) = joaat(\"GROUP_SMG\") (computed), same group test as IS_WEAPON_RIFLE/SHOTGUN; used in 'RIFLE || SHOTGUN || A3A1' long-gun checks; IS_WEAPON_SMG sorts after SHOTGUN so the engine word differs, name only spells the group inside (RIFLE,SHOTGUN)"
}
```
