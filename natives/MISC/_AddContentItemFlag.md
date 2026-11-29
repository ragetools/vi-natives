---
ns: MISC
confidence: rage.tools estimate low
---
## _ADD_CONTENT_ITEM_FLAG

```c
// 0xC9C018F36DC45F85
void _ADD_CONTENT_ITEM_FLAG(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCD5B0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MISC::_ADD_CONTENT_ITEM_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, System.Guid, flag hash): 143ceb090 converts the Guid (145335670) and 142b356e0 finds the hash in map DAT_1492dff90 (0x50-byte entries) then 142b32e30 adds the flag; scripts call it when 0x91F7 (_HAS_CONTENT_ITEM_FLAG estimate, same map) is false; noun from that estimate; sorts before _ADD_CONTENT_LOCATION_TAG"
}
```
