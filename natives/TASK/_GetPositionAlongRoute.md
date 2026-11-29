---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_POSITION_ALONG_ROUTE

```c
// 0x996762451A138FFA
BOOL _GET_POSITION_ALONG_ROUTE(int p0, float p1, Any* p2, Any* p3);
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
 "rva": "0x04A85570",
 "calls": 26,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "route id checked by 141ca4790 and fetched by 141ca4760 (waypoint route store), 1455b0e10(route, &pos, float distance, ...) writes a Vector3, returns true when the route exists; callers pair it with GET_WAYPOINT_DISTANCE_ALONG_ROUTE and WAYPOINT_RECORDING_GET_CLOSEST_WAYPOINT"
}
```
