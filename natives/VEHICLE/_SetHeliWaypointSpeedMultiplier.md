---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_HELI_WAYPOINT_SPEED_MULTIPLIER

```c
// 0x004EEA922F2370BD
void _SET_HELI_WAYPOINT_SPEED_MULTIPLIER(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3330",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_HELI_WAYPOINT_SPEED_MULTIPLIER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> FUN_1444ee4f0: vehicle type 5 or 6, vehicle task 0x1ff +0x5f4 = clamp(value, 1.0, max); scripts pass 1.0/3.0 beside 0x1003 (_SET_HELI_WAYPOINT_PLAYBACK_SCALE estimate, same task +0x878) and SET_VEHICLE_STEER_BIAS; must sort after 0x1003"
}
```
