---
ns: MAP
aliases: ["_PLAYER_ADD_ROUTE_TO_COORD"]
confidence: rage.tools estimate low
---
## _PLAYER_MARK_WAYPOINT_TO_COORD

```c
// 0x6D028598F91FEBEC
void _PLAYER_MARK_WAYPOINT_TO_COORD(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504420",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MAP::_PLAYER_MARK_WAYPOINT_TO_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "0x0CC0's body with a coordinate target on the same waypoint component and the same mode 0/1 split; scripts call it with mode 0 when no blip is found."
}
```
