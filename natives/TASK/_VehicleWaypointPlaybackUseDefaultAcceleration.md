---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _VEHICLE_WAYPOINT_PLAYBACK_USE_DEFAULT_ACCELERATION

```c
// 0xEF7C1021FB479A54
void _VEHICLE_WAYPOINT_PLAYBACK_USE_DEFAULT_ACCELERATION(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A97060",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(vehicle) -> FUN_144a98950: the same waypoint task controller +0x450 reset by FUN_144a15610 (the reset branch of 0x20A0); called beside VEHICLE_WAYPOINT_PLAYBACK_USE_DEFAULT_SPEED; bracket RESUME..USE_DEFAULT_SPEED"
}
```
