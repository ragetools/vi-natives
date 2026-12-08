---
ns: MAP
aliases: ["_GET_WAYPOINT_COORDS"]
confidence: verified-medium
---
## _GET_ACTIVE_WAYPOINT_COORDS

```c
// 0x3C0878C4D64CF2F8
Vector3 _GET_ACTIVE_WAYPOINT_COORDS();
```

Returns the world coordinates of the currently active waypoint, or `(0.0, 0.0, 0.0)` when no waypoint is active.

Tested in the game on build 1.0.2.1 from a script fiber:
- Returned `(0.0, 0.0, 0.0)` when `IS_WAYPOINT_ACTIVE()` was `false`.
- Immediately returned the exact `(x, y, z)` coordinates passed to `_SET_NEW_WAYPOINT_AT_COORD` (for both `p3 = 0` and `p3 = 1`), and returned `(0.0, 0.0, 0.0)` again immediately after `SET_WAYPOINT_OFF()` or `_CLEAR_ACTIVE_WAYPOINTS(0)`.

## Return value
World coordinates of the active waypoint, or `(0.0, 0.0, 0.0)` if none is active.

## Examples
Read the active waypoint coordinates

```cpp
if (MAP::IS_WAYPOINT_ACTIVE()) {
    Vector3 wp = MAP::_GET_ACTIVE_WAYPOINT_COORDS();
}
```

## Research
```json
{
 "rva": "0x044BE440",
 "calls": 28,
 "arg_cells": 0,
 "return_cells": 2,
 "evidence": "FUN_1444f6450(out) -> FUN_1422adab0(*(0x1474fc268), out): vector from the manager IS_WAYPOINT_ACTIVE reads (0x140d8a740 -> same 0x140d8a760 getter); every call site is guarded by IS_WAYPOINT_ACTIVE and measures distance to the result; sorts GET_ACTIVE_VEHICLE_MISSION_TYPE < it < GET_BLIP_COORDS [RDR2 same native: _GET_"
}
```
