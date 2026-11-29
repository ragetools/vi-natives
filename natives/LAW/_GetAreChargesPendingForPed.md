---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_ARE_CHARGES_PENDING_FOR_PED

```c
// 0x43D99B6876AB6B17
BOOL _GET_ARE_CHARGES_PENDING_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E84C70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_GET_ARE_CHARGES_PENDING_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> law component 14053c150, returns bit 4 of byte +0x10; script checks it on PLAYER_PED_ID near IS_LAW_INCIDENT_ACTIVE"
}
```
