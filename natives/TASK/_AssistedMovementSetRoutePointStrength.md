---
ns: TASK
aliases: ["_ASSISTED_MOVEMENT_SET_ROUTE_BLEND"]
confidence: rage.tools exe-ghidra-consensus
---
## _ASSISTED_MOVEMENT_SET_ROUTE_POINT_STRENGTH

```c
// 0x4544C83986B3008B
void _ASSISTED_MOVEMENT_SET_ROUTE_POINT_STRENGTH(Hash route, float value, int pointIndex);
```

## Parameters
* **route**:
* **value**:
* **pointIndex**:

## Research
```json
{
 "rva": "0x04A7ED20",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(route hash, float, int): finds the route by hash in DAT_14a922bb0 (stride 0x1140, count of points +0x1124) and applies the float to one point, or all when -1, via callback; script sets 1.0 after USE_WAYPOINT_RECORDING_AS_ASSISTED_MOVEMENT_ROUTE, 0 later | blind second reading: _ASSISTED_MOVEMENT_SET_ROUTE_POINT_STRENGTH"
}
```
