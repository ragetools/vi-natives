---
ns: MAP
aliases: ["_GET_WAYPOINT_COORDS"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_ACTIVE_WAYPOINT_COORDS

```c
// 0x3C0878C4D64CF2F8
Vector3 _GET_ACTIVE_WAYPOINT_COORDS();
```

## Return value

## Research
```json
{
 "rva": "0x044BE440",
 "calls": 28,
 "arg_cells": 0,
 "return_cells": 2,
 "evidence": "FUN_1444f6450(out) -> FUN_1422adab0(*(0x1474fc268), out): vector from the manager IS_WAYPOINT_ACTIVE reads (0x140d8a740 -> same 0x140d8a760 getter); every call site is guarded by IS_WAYPOINT_ACTIVE and measures distance to the result; sorts GET_ACTIVE_VEHICLE_MISSION_TYPE < it < GET_BLIP_COORDS"
}
```
