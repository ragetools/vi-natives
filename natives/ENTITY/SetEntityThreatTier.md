---
ns: ENTITY
confidence: rage.tools estimate low
---
## SET_ENTITY_THREAT_TIER

```c
// 0x9BA014F6206A6627
void SET_ENTITY_THREAT_TIER(Ped p0, int p1);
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
 "estimate": "PED::_SET_ENTITY_THREAT_TIER",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes int +0x170 of the targeting component (slot 0x40; +0x74 bit29 is SET_ALLOW_LOCKON_TO_PED_IF_FRIENDLY); scripts set 4 or 6 on combat peds and 0 to reset."
}
```
