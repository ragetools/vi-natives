---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _GET_ROAD_NODE_SPEED_LIMIT

```c
// 0x59394921903842F9
float _GET_ROAD_NODE_SPEED_LIMIT(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445EC50",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(node id, bool) -> float: 144483670 resolves the node in path region [0x14a9e88c0]+0xc30 (0x34 stride) and returns half-float +0x24, times 2.237 (m/s to mph, 14127b340) when the bool is set, -1 if invalid; scripts take the node from _FIND_CLOSEST_VEHICLE_NODE and scale it for a cruise speed"
}
```
