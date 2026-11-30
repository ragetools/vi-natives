---
ns: MAP
confidence: rage.tools estimate low
---
## _GET_ALL_ZONES_OF_TYPE_AT_COORD

```c
// 0x5741C9BD35C97D02
void _GET_ALL_ZONES_OF_TYPE_AT_COORD(Vector3 p0, Hash p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BCA550",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MAP::_GET_ALL_ZONES_OF_TYPE_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "walks table DAT_14a9ec5a8, matches type hash at +0x18 +0x70, point-in-shape vfunc +0x40, appends results (helpers shared with GET_APPROX_FLOOR_FOR_POINT); script calls it four times with different type hashes"
}
```
