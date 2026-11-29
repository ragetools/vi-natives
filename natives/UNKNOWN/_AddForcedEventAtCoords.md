---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _ADD_FORCED_EVENT_AT_COORDS

```c
// 0xD66CDDD3B29DCF00
void _ADD_FORCED_EVENT_AT_COORDS(int p0, int p1, float p2, Vector3 p3, int p4, int p5, int p6, int p7, int p8, int p9);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:

## Research
```json
{
 "rva": "0x0445C500",
 "calls": 11,
 "arg_cells": 11,
 "return_cells": 0,
 "estimate": "UNKNOWN::_ADD_FORCED_EVENT_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: helper 1444882b0: time-now(145351dc0) minus float*k, get-or-create entry keyed by arg0 hash in 0x70-stride map 14ab76ad0, append two hashes, then a 0x50 record (vec + 3 ints) and a (time,arg1) list, mark dirty via 145b34640; D9EA clears the same map; robbery scripts; noun invented, sorts before CHANGE_PLAYER_PED"
}
```
