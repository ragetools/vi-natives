---
ns: VEHICLE
aliases: ["_FORCE_VEHICLE_ENGINE_OFF"]
confidence: rage.tools estimate low
---
## _FORCE_VEHICLE_ENGINE_STAY_ON

```c
// 0x480A9699F266E31D
void _FORCE_VEHICLE_ENGINE_STAY_ON(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A818A0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_FORCE_VEHICLE_ENGINE_STAY_ON",
 "estimate_confidence": "low",
 "estimate_evidence": "Gets or adds component 0x30011 (getter shared with SET_VEHICLE_ROAD_LINK_FORCED), sets override bit 3 of +0x3078 and +0x1e5e = toggle; a boat script calls it with 1 after SET_VEHICLE_ENGINE_ON and SET_BOAT_ANCHOR(0), and after a waypoint task."
}
```
