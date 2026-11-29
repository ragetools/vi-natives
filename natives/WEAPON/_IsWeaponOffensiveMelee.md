---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_OFFENSIVE_MELEE

```c
// 0xFE84299D7CB33EB1
BOOL _IS_WEAPON_OFFENSIVE_MELEE(int p0);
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
 "estimate": "WEAPON::_IS_WEAPON_OFFENSIVE_MELEE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weaponHash)->bool: 144aa6810 = info+0x110 first entry ->+0x10 ->+0x1c == 2 AND NOT info+0x362 bit 0x20 (the bit 0xC76F returns, a harmless-item flag); called beside IS_WEAPON_MELEE_WEAPON/_ONE_HANDED"
}
```
