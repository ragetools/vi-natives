---
ns: MAP
aliases: ["_CLEAR_GPS_ROUTE_FOR_PLAYER"]
confidence: rage.tools estimate low
---
## _CLEAR_GROUP_POI_STATE

```c
// 0xC2195EB4C8D8B319
void _CLEAR_GROUP_POI_STATE(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445CAE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MAP::_CLEAR_GROUP_POI_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "thunk to 142b3c700: looks the 32-bit id up in map 147bdb968 of the same POI manager and applies the referenced value; shared.cs passes a state hash compared with interacting/exhausted/blocked"
}
```
