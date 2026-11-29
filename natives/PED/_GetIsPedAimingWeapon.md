---
ns: PED
confidence: rage.tools estimate low
---
## _GET_IS_PED_AIMING_WEAPON

```c
// 0xFD2A24DE2B008690
BOOL _GET_IS_PED_AIMING_WEAPON(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCB1C0",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_IS_PED_AIMING_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> combat component FUN_144fa1860 +0xe6a bit0 (IS_PED_SHOOTING reads +0xe58 bit1 of the same component); scripts gate on it before getting the player's weapon and testing whether the camera points at a target; bit meaning guessed"
}
```
