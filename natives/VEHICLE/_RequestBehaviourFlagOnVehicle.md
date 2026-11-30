---
ns: VEHICLE
aliases: ["_REMOVE_VEHICLE_AUTOPILOT_SPEED_LIMIT"]
confidence: rage.tools estimate low
---
## _REQUEST_BEHAVIOUR_FLAG_ON_VEHICLE

```c
// 0x56E97964CDFBF2A6
void _REQUEST_BEHAVIOUR_FLAG_ON_VEHICLE(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2280",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_REQUEST_BEHAVIOUR_FLAG_ON_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle AI task 0x1e2: sets bit 1 of +0x25c, and flag 0x40000 of subtask 0x1d2 +0x270; story script calls (veh,1) right after an autopilot-to-coord task with speed 256.0, i.e. lifting the speed cap"
}
```
