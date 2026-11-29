---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_COMBAT_PED_DAMAGED_BY_WEAPON

```c
// 0xB69A3A0D00B0BF4C
void _STAT_COMBAT_PED_DAMAGED_BY_WEAPON(Entity p0, unsigned int p1);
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
 "estimate_evidence": "confidence:low: (ped, weapon hash) -> 14447cfb0: CPed via 14526e340, weapon info 1450e1440, then 141bd1440 on manager DAT_14ab56e38 with an event-like struct (vtable 0x1461c0200, flags 0x180) that ends in a stats message; scripts pass the player's GET_CURRENT_PED_WEAPON or 0x13A8DC79/0x5595784F; operation word a guess"
}
```
