---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_ACCELERATION

```c
// 0x20A01C981840D3DE
void _VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_ACCELERATION(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96EE0",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) -> FUN_144a98ad0: the vehicle's waypoint task (FUN_144a98810), controller at +0x450: value >0 is clamped to <=0.25 and set (FUN_144a155d0), else reset (FUN_144a15610); VEHICLE_WAYPOINT_PLAYBACK_OVERRIDE_SPEED writes the same +0x450 controller (FUN_1449c4590); bracket GET_IS_PAUSED..OVERRIDE_SPEED; scripts pass 0.25/0.5/1.25"
}
```
