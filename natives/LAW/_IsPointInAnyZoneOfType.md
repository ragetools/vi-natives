---
ns: LAW
confidence: rage.tools estimate low
---
## _IS_POINT_IN_ANY_ZONE_OF_TYPE

```c
// 0xB1753F84B3925BEB
BOOL _IS_POINT_IN_ANY_ZONE_OF_TYPE(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1B160",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_POINT_IN_ANY_ZONE_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 140b1ff20(Vector3, type) -> 145475f90(type, &pos, 0x1ffff) over zone manager 0x1499ab288 (neighbour of 140b1ff50 that 0xDF23 uses); scripts pass entity coords or _GET_SCRIPT_AREA_POSITION with 0 or 4"
}
```
