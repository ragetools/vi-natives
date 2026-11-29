---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_GET_POI_GPS_ID

```c
// 0x5EFC49F088F38578
BOOL _TRY_GET_POI_GPS_ID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92C10",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MAP::_TRY_GET_POI_GPS_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, &int) -> bool: 142b15f70 lookup in DAT_1498f80b8 returns an int (true when nonzero); the script uses it when no waypoint is active (IS_WAYPOINT_ACTIVE) and requires it > 0"
}
```
