---
ns: MISC
confidence: rage.tools estimate low
---
## _TRACK_GET_ROUTE_PRIORITY_AT_INDEX

```c
// 0x8C3B1C2AAB1A95DF
BOOL _TRACK_GET_ROUTE_PRIORITY_AT_INDEX(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A96210",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRACK_GET_ROUTE_PRIORITY_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (track id, index, &int) -> bool: 142e11120 = same map, route by index (142e12140), writes +0x34; the script keeps the route with the largest value as default; pairs with 0x8C17 (same field by hash) and sorts after 0xEC73"
}
```
