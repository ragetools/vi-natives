---
ns: HUD
confidence: verified-medium
---
## _SET_NEW_WAYPOINT_AT_COORD

```c
// 0x43D5F41AED047FF0
void _SET_NEW_WAYPOINT_AT_COORD(float x, float y, float z, int p3);
```

Sets the active map waypoint to the given world coordinates.

Tested in the game on build 1.0.2.1 from a script fiber:
- Calling `_SET_NEW_WAYPOINT_AT_COORD(x, y, z, 0)` immediately made `IS_WAYPOINT_ACTIVE()` return `true` and `_GET_ACTIVE_WAYPOINT_COORDS()` return the exact `(x, y, z)` coordinates (both immediately and 20 frames later).
- Calling `_SET_NEW_WAYPOINT_AT_COORD(x, y, z, 1)` also immediately set the active waypoint (`IS_WAYPOINT_ACTIVE() == true` and `_GET_ACTIVE_WAYPOINT_COORDS() == (x, y, z)`).
- Waypoints set with either `p3 = 0` or `p3 = 1` were cleared by `SET_WAYPOINT_OFF()` and `_CLEAR_ACTIVE_WAYPOINTS(0)`, but were not cleared by `_CLEAR_ACTIVE_WAYPOINTS(1)` or `CLEAR_GPS_PLAYER_WAYPOINT()`.

## Parameters
* **x**: World X coordinate for the waypoint.
* **y**: World Y coordinate for the waypoint.
* **z**: World Z coordinate for the waypoint.
* **p3**: Unknown integer flag/mode; both `0` and `1` set the active waypoint slot cleared by `_CLEAR_ACTIVE_WAYPOINTS(0)`.

## Examples
Set a map waypoint 250 m east of the player

```cpp
Vector3 pos = ENTITY::GET_ENTITY_COORDS(PLAYER::PLAYER_PED_ID(), TRUE);
HUD::_SET_NEW_WAYPOINT_AT_COORD(pos.x + 250.0f, pos.y, pos.z, 0);
```

## Research
```json
{
 "rva": "0x044C3730",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(x, y, z, int) -> FUN_1444edda0: with the local player's GPS component (FUN_145542460 on DAT_14ab56e38 via FUN_144da6540) sends a route event (vtable 0x146625d80, FUN_1428251f0), otherwise FUN_1422e06e0 on the waypoint manager FUN_140d8a760; scripts pass coords from header data; GTA V SET_NEW_WAYPOINT takes 2 floats, here 4 cells"
}
```
