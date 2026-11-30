---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_COMBAT_PED_DAMAGED_BY_WEAPON

```c
// 0xB69A3A0D00B0BF4C
void _STAT_COMBAT_PED_DAMAGED_BY_WEAPON(Ped p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04463520",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "STATS::_STAT_COMBAT_PED_DAMAGED_BY_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the ped, builds a weapon damage-like record (vtable 0x1461c0200, flags 0x180, weapon hash) and passes it to manager 0x14ab56e38 (141bd1440); missions call it on tagged peds with a weapon hash; name guessed"
}
```
