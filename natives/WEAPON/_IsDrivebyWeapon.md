---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_DRIVEBY_WEAPON

```c
// 0x15E60C8CAACBDB32
BOOL _IS_DRIVEBY_WEAPON(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88BF0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_DRIVEBY_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: weapon/item hash -> item table DAT_14a922fa0, record+0x10 -> +0x1c category tested against {5,14,15,16} (mask 0x1c020); callers near IS_WEAPON_A_GUN; DRIVEBY is the earlier estimate"
}
```
