---
ns: MAP
confidence: verified-medium
---
## SET_WAYPOINT_OFF

```c
// 0xFDF2CBC60573BE17
void SET_WAYPOINT_OFF();
```

Clears the currently active map waypoint.

Tested in the game on build 1.0.2.1 from a script fiber: after setting a waypoint with `_SET_NEW_WAYPOINT_AT_COORD`, calling `SET_WAYPOINT_OFF()` immediately made `IS_WAYPOINT_ACTIVE()` return `false` and `_GET_ACTIVE_WAYPOINT_COORDS()` return `(0.0, 0.0, 0.0)`.

## Examples
Clear the active waypoint if one is set

```cpp
if (MAP::IS_WAYPOINT_ACTIVE()) {
    MAP::SET_WAYPOINT_OFF();
}
```

## Research
```json
{
 "rva": "0x044C4050",
 "calls": 8,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "hash identity: GTA VI hash = swapped+inverted rdr3 hash 0xFA8C41E8020D3439 (SET_WAYPOINT_OFF)"
}
```
