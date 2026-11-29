---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_DRIVING_WAYPOINT_LATERAL_OFFSET

```c
// 0xE692876F0EBD24C2
void _SET_DRIVING_WAYPOINT_LATERAL_OFFSET(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F2A0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) -> 144a98810 finds the vehicle's waypoint-playback task (type 0x1d0, same getter as the core 144a98a10 of VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_SPEED), writes +0x550, then 14064d4c0 rebuilds the route points (+0x478, count +0x15f0) offset along cross(segment, up) by that float; scripts lerp it -6.9..2.5 / -25 with steering input next to OVERRIDE_SPEED; bracket SET_DOOR_ALLOWED_TO_BE_"
}
```
