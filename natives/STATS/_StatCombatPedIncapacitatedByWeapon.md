---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_COMBAT_PED_INCAPACITATED_BY_WEAPON

```c
// 0xF35BC47A65EE8036
void _STAT_COMBAT_PED_INCAPACITATED_BY_WEAPON(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04463580",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_COMBAT_PED_INCAPACITATED_BY_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped and weapon info, ensures the incapacitation component, then 141b93300 posts a message with the ped position; callers pass weaponspec_alligator_default or a weapon hash on a story ped; name guessed"
}
```
