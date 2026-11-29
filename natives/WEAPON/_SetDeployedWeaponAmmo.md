---
ns: WEAPON
confidence: rage.tools estimate low
---
## _SET_DEPLOYED_WEAPON_AMMO

```c
// 0xDE70272384A816A7
BOOL _SET_DEPLOYED_WEAPON_AMMO(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8EE30",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_SET_DEPLOYED_WEAPON_AMMO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (weapon object, int) -> bool: same weapon component, 141017ef0(comp, n) then 141154cf0(+0x14, +0x28) result == n; called with 0 together with 0x2EC7 on the placed rifle; see 0x2EC7 for the order conflict"
}
```
