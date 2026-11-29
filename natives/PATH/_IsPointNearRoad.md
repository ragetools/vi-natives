---
ns: PATH
confidence: rage.tools estimate low
---
## _IS_POINT_NEAR_ROAD

```c
// 0xFB33AC25CE400982
BOOL _IS_POINT_NEAR_ROAD(Vector3 p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445FEB0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PATH::_IS_POINT_NEAR_ROAD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vec, bool) -> bool: 1410695f0(vec, bool, -1.0, 0); scripts use it where IS_POINT_ON_ROAD failed and with IS_VEHICLE_ON_ALL_WHEELS; surface test not read"
}
```
