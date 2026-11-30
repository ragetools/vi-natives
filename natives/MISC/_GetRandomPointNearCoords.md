---
ns: MISC
aliases: ["_GET_RANDOM_SPAWN_POINT_NEAR_COORDS"]
confidence: rage.tools estimate low
---
## _GET_RANDOM_POINT_NEAR_COORDS

```c
// 0xFCFD91BD6D03E398
BOOL _GET_RANDOM_POINT_NEAR_COORDS(Vector3 p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1AFB0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_RANDOM_POINT_NEAR_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1bbf0 runs a spatial query (145024b40, up to 32 hits, callback 143c1be30) around the given position, picks one hit with the RNG and writes it to the struct; story000 reads out.f_8 (a position) when it returns true."
}
```
