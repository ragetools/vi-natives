---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_OFFENSIVE_RANGED

```c
// 0xD1DAA875D0BA4118
BOOL _IS_WEAPON_OFFENSIVE_RANGED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8B430",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_OFFENSIVE_RANGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weaponHash)->bool: 14213ba50 = info+0x34a bit 0x80 AND NOT info+0x362 bit 0x20; scripts use 'IS_WEAPON_A_GUN || C0BF || D1DA' as the player is armed; bracket (FE84,0x6B75)"
}
```
