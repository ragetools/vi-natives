---
ns: MAP
confidence: rage.tools model-verified-medium
---
## CLEAR_GPS_PLAYER_WAYPOINT

```c
// 0xACE77ABDA781F87A
void CLEAR_GPS_PLAYER_WAYPOINT();
```

Clears the player's GPS waypoint route without faulting when none is active.

Tested in the game on build 1.0.2.1 from a script fiber: calling `CLEAR_GPS_PLAYER_WAYPOINT()` completed without faulting, but did **not** clear waypoints placed via `_SET_NEW_WAYPOINT_AT_COORD` (`IS_WAYPOINT_ACTIVE()` remained `true` 15 frames later for both `p3 = 0` and `p3 = 1`). Use `SET_WAYPOINT_OFF()` or `_CLEAR_ACTIVE_WAYPOINTS(0)` to clear script-placed waypoints.

## Research
```json
{
 "rva": "0x044BC820",
 "calls": 12,
 "arg_cells": 0,
 "return_cells": 0
}
```
