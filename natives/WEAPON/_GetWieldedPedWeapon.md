---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_WIELDED_PED_WEAPON

```c
// 0x16960EE3286DA07D
int _GET_WIELDED_PED_WEAPON(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A87D80",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_WIELDED_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "CPed + filter struct (bool at +6) -> 142565fb0/141323950 (shared with GET_BEST_PED_WEAPON) picks an inventory entry, returns entry +0x78 -> +0x20 weapon hash; story000 stores it for a perschar ped"
}
```
