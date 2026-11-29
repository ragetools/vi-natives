---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_INCIDENT_SEARCH_FLAG

```c
// 0xD92913E9176047D0
void _SET_WANTED_INCIDENT_SEARCH_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91C20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_INCIDENT_SEARCH_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool): wanted incident (type 1) -> 142f50e00 writes bool to +0xb240 bit 61, then re-runs 1413cd480 on the search centre +0x2ad0; scripts call it after the incident setup natives; what the bit means is open"
}
```
