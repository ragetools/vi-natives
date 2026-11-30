---
ns: LAW
aliases: ["_SET_WANTED_INCIDENT_SEARCH_FLAG"]
confidence: rage.tools estimate low
---
## _SET_WANTED_DISPATCH_SEARCH_ENABLED

```c
// 0xD92913E9176047D0
void _SET_WANTED_DISPATCH_SEARCH_ENABLED(int p0, BOOL p1);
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
 "estimate": "LAW::_SET_WANTED_DISPATCH_SEARCH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes the bool to bit 61 of incident flags +0xb240 then re-runs 1413cd480, which recomputes the search state from the search centre +0x2ad0; scripts call it last in incident setup with 1."
}
```
