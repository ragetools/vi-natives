---
ns: VEHICLE
aliases: ["_FREEZE_VEHICLE_IN_PLACE"]
confidence: rage.tools estimate low
---
## _FORCE_VEHICLE_HOLD_POSITION

```c
// 0xDC987046E61C3B9E
void _FORCE_VEHICLE_HOLD_POSITION(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81900",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FORCE_VEHICLE_HOLD_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets bit 1 of +0x7e9 of the component shared with TASK_BOAT_MISSION (clearing bit 3 of +0x7e8 when on); boat and seaplane scripts set it to 1 when parking and 0 right after VEHICLE_WAYPOINT_PLAYBACK_RESUME."
}
```
