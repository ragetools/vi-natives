---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_PED_DETACH_ALL_PROPS

```c
// 0x4C1B2FDA9FA72AB4
void _REQUEST_PED_DETACH_ALL_PROPS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C119D0",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_PED_DETACH_ALL_PROPS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): for each of up to 6 attached objects (type 4): if 141f7d270(ped, obj) set ped component 144ef6280 +0x53 bit 0x40, else 141bd34a0(obj comp 1450da490, bool); the per-object request is unread; after _REQUEST_ENTITY_VISIBILITY_TRACKING, family with D3DC/7564 and resets CAFC/FF89"
}
```
