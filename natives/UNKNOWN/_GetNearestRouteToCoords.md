---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_NEAREST_ROUTE_TO_COORDS

```c
// 0x59B3347D71B7FBF2
BOOL _GET_NEAREST_ROUTE_TO_COORDS(Vector3 p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445E220",
 "calls": 94,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "UNKNOWN::_GET_NEAREST_ROUTE_TO_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec, &id) -> bool: 144ed8850 scans 128 records (0xc70 stride at 14a184c20) for the closest within a radius and writes its id (+0xbe0); the id feeds C8F7/2570/C49E; noun guessed"
}
```
