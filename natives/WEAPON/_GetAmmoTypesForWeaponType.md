---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_AMMO_TYPES_FOR_WEAPON_TYPE

```c
// 0x0333B71EC5ECD7C7
BOOL _GET_AMMO_TYPES_FOR_WEAPON_TYPE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A81E10",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_AMMO_TYPES_FOR_WEAPON_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &int[] out) -> bool: same lookup and list copy as 0xCAFA over table DAT_14a922f88; the shared script uses it as the else branch of 0xCAFA with p0->f_B8 and reads out[0]"
}
```
