---
ns: MAP
confidence: rage.tools estimate low
---
## _BLIP_COPY

```c
// 0x5733B712B1BCAFC1
int _BLIP_COPY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BC3B0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MAP::_BLIP_COPY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (blip) -> int handle; 1444f8ad0: blip object (142a586a0), id +0x140, builds a new blip descriptor 145bb8ea0 (same builder family as the BLIP_ADD helpers) and registers it 140d3b910, returning the new handle; sorts _BLIP_ADD_STYLE < x < the override setters"
}
```
