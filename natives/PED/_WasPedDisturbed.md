---
ns: PED
confidence: rage.tools estimate low
---
## _WAS_PED_DISTURBED

```c
// 0x705DA09365327E60
BOOL _WAS_PED_DISTURBED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BDCCE0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_WAS_PED_DISTURBED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped)->bool: FUN_144bdd8d0 returns bit 7 of +0xe46 (bit 55 of the +0xe40 flag word that 0x9985 writes bit 12 of) on ped component FUN_144fa1860; no script call found; bracket 0x6432 < x < WAS_PED_KILLED_BY_STEALTH; adjective a guess"
}
```
