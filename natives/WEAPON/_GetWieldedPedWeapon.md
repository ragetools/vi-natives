---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_WIELDED_PED_WEAPON

```c
// 0x16960EE3286DA07D
int _GET_WIELDED_PED_WEAPON(Entity p0, BOOL p1);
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
 "estimate_evidence": "confidence:low: (ped, bool) -> hash: 142565fb0 picks an inventory entry with a filter struct (the bool at +6), returns entry +0x78 -> +0x20 weapon hash; story000 falls back to GET_CURRENT_PED_WEAPON when 0 and refills the clip; must sort after 5B53 and before GIVE_LOADOUT_TO_PED"
}
```
