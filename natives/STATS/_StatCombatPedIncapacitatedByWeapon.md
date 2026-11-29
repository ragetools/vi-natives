---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_COMBAT_PED_INCAPACITATED_BY_WEAPON

```c
// 0xF35BC47A65EE8036
void _STAT_COMBAT_PED_INCAPACITATED_BY_WEAPON(Entity p0, unsigned int p1);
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
 "estimate_evidence": "confidence:low: (ped, weapon hash) -> 14447ce50: CPed, weapon info, ped position 14062de50, ensures component 0x15 (can-be-incapacitated, added via 14052a0c0) then 141b93300 posts a stats message (vtable 0x1463eb3e0); script passes weaponspec_alligator_default for a kidnap victim; guess"
}
```
