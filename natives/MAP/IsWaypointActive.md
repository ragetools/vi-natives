---
ns: MAP
confidence: verified-medium
---
## IS_WAYPOINT_ACTIVE

```c
// 0x3954A11BDFD4E440
BOOL IS_WAYPOINT_ACTIVE();
```

Returns true if a map waypoint is currently active, false otherwise.

Tested in the game on build 1.0.2.1 from a script fiber:
- Returned `false` when no waypoint was set.
- Immediately returned `true` after calling `_SET_NEW_WAYPOINT_AT_COORD` (for both `p3 = 0` and `p3 = 1`).
- Immediately returned `false` after calling `SET_WAYPOINT_OFF()` or `_CLEAR_ACTIVE_WAYPOINTS(0)`.

## Return value
`true` if a waypoint is active, `false` otherwise.

## Examples
Read the current waypoint position when active

```cpp
if (MAP::IS_WAYPOINT_ACTIVE()) {
    Vector3 wp = MAP::_GET_ACTIVE_WAYPOINT_COORDS();
}
```

## Research
```json
{
 "rva": "0x044C0DE0",
 "calls": 43,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0x202B1BBFC6AB5EE4 (IS_WAYPOINT_ACTIVE)"
}
```
