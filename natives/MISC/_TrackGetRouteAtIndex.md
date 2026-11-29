---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _TRACK_GET_ROUTE_AT_INDEX

```c
// 0xEC73002D7CE1E4F7
BOOL _TRACK_GET_ROUTE_AT_INDEX(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A961B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(track id, index, &hash) -> bool: 142e11050 = same map, 142e12140 bounds-checks index < count and writes route +0x2c (the hash 0x8C17 matches); scripts compare it with their wanted route hash; noun from IRaceTrack"
}
```
