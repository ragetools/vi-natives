---
ns: MAP
aliases: ["_CLEAR_ACTIVE_PLAYER_ENTRIES"]
confidence: verified-medium
---
## _CLEAR_ACTIVE_WAYPOINTS

```c
// 0x70FC2BB90F213B00
void _CLEAR_ACTIVE_WAYPOINTS(int waypointType);
```

Clears active waypoints belonging to the given waypoint list type (`0` or `1`).

Tested in the game on build 1.0.2.1 from a script fiber:
- After setting a waypoint via `_SET_NEW_WAYPOINT_AT_COORD(..., 0)`, `_CLEAR_ACTIVE_WAYPOINTS(1)` left `IS_WAYPOINT_ACTIVE() == true`, whereas `_CLEAR_ACTIVE_WAYPOINTS(0)` immediately cleared it (`IS_WAYPOINT_ACTIVE() == false`, `_GET_ACTIVE_WAYPOINT_COORDS() == (0.0, 0.0, 0.0)`).
- After setting a waypoint via `_SET_NEW_WAYPOINT_AT_COORD(..., 1)`, `_CLEAR_ACTIVE_WAYPOINTS(0)` also cleared it (`IS_WAYPOINT_ACTIVE() == false`).

## Parameters
* **waypointType**: Waypoint list index (`0` clears the primary active waypoint slot read by `IS_WAYPOINT_ACTIVE`; `1` targets the secondary waypoint list).

## Examples
Clear primary active waypoints

```cpp
MAP::_CLEAR_ACTIVE_WAYPOINTS(0);
```

## Research
```json
{
 "rva": "0x044FCF20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Waypoint manager (SharedBy29, used by SET_WAYPOINT_OFF/_PLAYER_MARK_WAYPOINT_TO_COORD): type 0 removes every 0xC0 waypoint at +0x30, type 1 those at +0x360, same type arg as _PLAYER_MARK_WAYPOINT_TO_COORD; gamemodes calls it in that native's else branch."
}
```
