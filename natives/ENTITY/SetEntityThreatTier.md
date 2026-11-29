---
ns: ENTITY
confidence: rage.tools estimate low
---
## SET_ENTITY_THREAT_TIER

```c
// 0x9BA014F6206A6627
void SET_ENTITY_THREAT_TIER(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6C70",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::SET_ENTITY_THREAT_TIER",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: (ped,int): targeting component FUN_144ef6280 (+0x74 bit29 is SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY, +0x158..+0x168 profile hashes) +0x170 = int; values 0,3,4,6 on combat peds; the RDR2 name sorts inside (SET_ENABLE_HANDCUFFS, SET_FORMATION_AUTO_ASSIGN_POSITION) and is untaken; the code does not show the int is a threat tier"
}
```
