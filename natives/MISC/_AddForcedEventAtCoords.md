---
ns: MISC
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
 "estimate": "MISC::_ADD_FORCED_EVENT_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "1444882B0: time now minus float, get-or-create entry keyed by the hash in a 0x70-stride map, appends two hashes and a 0x50 record (coords + ints); robbery scripts call it with Hash(\"bank\") and the robbery location."
}
```
