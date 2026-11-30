---
ns: MAP
confidence: rage.tools estimate low
---
## _IS_STORED_ROUTE_TO_COORD

```c
// 0x78E472443269B83F
BOOL _IS_STORED_ROUTE_TO_COORD(int p0, Vector3 p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04503A50",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MAP::_IS_STORED_ROUTE_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "builds a target from coords and tests it with FUN_1413e9150 (mode 0) / FUN_1413e9340 (mode 1) against the same route lists (+0x20/+0x330, +0x350/+0x660) as 0x8F65, its coord counterpart"
}
```
