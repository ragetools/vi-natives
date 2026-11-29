---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_IS_POI_OPEN_AT_TIME

```c
// 0x8FA3EB75D0CF4B5B
BOOL _TRY_IS_POI_OPEN_AT_TIME(Any* p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E92E10",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MAP::_TRY_IS_POI_OPEN_AT_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64, i64, i64) -> bool via 141b81660 (the decompile halts); one call next to GET_CLOCK_HOURS; the name follows the model estimate and the order only"
}
```
