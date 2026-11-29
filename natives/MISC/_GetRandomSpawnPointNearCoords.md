---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_RANDOM_SPAWN_POINT_NEAR_COORDS

```c
// 0xFCFD91BD6D03E398
BOOL _GET_RANDOM_SPAWN_POINT_NEAR_COORDS(Vector3 p0, Any* p1);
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
 "estimate": "MISC::_GET_RANDOM_SPAWN_POINT_NEAR_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords, &struct) -> bool: 143c1bbf0 runs a spatial query (145024b40, kind 0x6d, callback 143c1be30, up to 32 hits) from the player (DAT_14ab56e38), picks one with the RNG DAT_146df5b88 and writes it (+8 vector, +0x10, +0x18); scripts test out.f_8 against the zero vector; what is collected is a guess; sorts after the GET_ law getters, before 0x15FA (HAS_)"
}
```
