---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_ARE_CHARGES_PENDING_FOR_PED

```c
// 0x43D99B6876AB6B17
BOOL _GET_ARE_CHARGES_PENDING_FOR_PED(Ped p0);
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
 "estimate_evidence": "Resolves ped, takes its law/wanted component (14053c150, shared with _GET_WANTED_INCIDENT_FOR_PED) and returns bit 4 of byte +0x10. Script checks it on PLAYER_PED_ID. Meaning of the bit a guess."
}
```
