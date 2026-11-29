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
 "estimate_evidence": "confidence:low: (weapon hash) -> weapon info 1411ffe60, sub-record +0x10 field +0x30 == 4 (4 = projectile in GTA V's fire-type enum, unverified here); scripts list it with binoculars, camera 0x1BBE, 0x62B3, 0xC76F, 0xB83C as non-standard weapons; before IS_WEAPON_KNIFE"
}
```
