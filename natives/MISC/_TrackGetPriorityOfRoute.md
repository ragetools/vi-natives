---
ns: MISC
confidence: rage.tools estimate low
---
## _TRACK_GET_PRIORITY_OF_ROUTE

```c
// 0x8C17104C8C667C32
BOOL _TRACK_GET_PRIORITY_OF_ROUTE(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A96150",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRACK_GET_PRIORITY_OF_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (track id, route hash, &int) -> bool: 142e111f0 = same map, 142e0c270 finds the route whose +0x2c equals the hash and writes its int +0x34 (the field 0x8C3B reads by index); the script uses it as an existence test before falling back to the route with the largest value; \"priority\" is a guess for +0x34"
}
```
