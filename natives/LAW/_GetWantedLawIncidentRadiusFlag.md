---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_WANTED_LAW_INCIDENT_RADIUS_FLAG

```c
// 0x7889750644D82A6E
BOOL _GET_WANTED_LAW_INCIDENT_RADIUS_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E884E0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_GET_WANTED_LAW_INCIDENT_RADIUS_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incidentId, includeInactive) -> bool: 143eaf370 returns bit7 of +0xb26f of a wanted incident, the same bit 140f4bde0 uses to pick the +0/+8 radius field; scripts pass it as the flag argument of _GET_WANTED_INCIDENT_TYPE_SEARCH_RADIUS and 0xCBFB; what the bit means is unknown"
}
```
