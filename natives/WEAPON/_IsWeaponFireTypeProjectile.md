---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_FIRE_TYPE_PROJECTILE

```c
// 0x0D4F891477B49152
BOOL _IS_WEAPON_FIRE_TYPE_PROJECTILE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B0D0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_FIRE_TYPE_PROJECTILE",
 "estimate_confidence": "low",
 "estimate_evidence": "Weapon info 1411ffe60 sub-record +0x10 field +0x30 == 4 (projectile in GTA V's fire-type enum, unverified); scripts list it with binoculars, camera, fishing rod and 0xB83C."
}
```
