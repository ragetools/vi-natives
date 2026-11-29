---
ns: HUD
confidence: rage.tools estimate low
---
## _CLEAR_GPS_POI_ROUTE

```c
// 0x24F432657ED52B5A
void _CLEAR_GPS_POI_ROUTE(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445CA90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "HUD::_CLEAR_GPS_POI_ROUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64, i64): thunk to 142b38e40 in the 0x142b1..0x142b3 manager (DAT_1498f80b8, the one behind the TRY_GET_POI_ getters); one call in shared"
}
```
