---
ns: MAP
aliases: ["_CLEAR_GPS_POI_ROUTE"]
confidence: rage.tools estimate low
---
## _CLEAR_GROUP_POI_INFO

```c
// 0x24F432657ED52B5A
void _CLEAR_GROUP_POI_INFO(Any p0, Any p1);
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
 "estimate": "MAP::_CLEAR_GROUP_POI_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "thunk to 142b38e40: under lock 147bd78e0 finds the 64-bit key in map 147bd79a8 (the POI manager behind the TRY_GET_POI getters) and works on the entry with the struct; one call in shared.cs"
}
```
