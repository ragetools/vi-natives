---
ns: VEHICLE
aliases: ["_GET_NAVIGATION_LIMIT_AT_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_VEHICLE_ROAD_SPEED_LIMIT

```c
// 0x46E82A5954F3ADAE
float _GET_VEHICLE_ROAD_SPEED_LIMIT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84AB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns -1.0 if vehicle invalid; else a float looked up from road/segment data at the vehicle position, or a vehicle default. One call site, result stored as state in a vehicle scene. Exact meaning a guess. | third blind reading agrees: _GET_NEARBY_SPEED_LIMIT_FOR_VEHICLE"
}
```
