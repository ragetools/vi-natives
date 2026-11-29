---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _SIMULATED_ROUTE_GET_COORD_AND_DIRECTION

```c
// 0xC192853F65E4A3DC
void _SIMULATED_ROUTE_GET_COORD_AND_DIRECTION(int p0, float p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04462CE0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(route, float, &vector, &vector): 14447e680 queues a query with callbacks 14447e6e0; scripts pass the route after SIMULATED_ROUTE_IS_LOADED and 1.0 or a computed fraction, then add the two outputs (point + direction); bracket _SIMULATED_ROUTE_EXISTS..SIMULATED_ROUTE_GET_ETA"
}
```
