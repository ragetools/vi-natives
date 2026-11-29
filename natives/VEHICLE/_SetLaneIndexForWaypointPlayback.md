---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LANE_INDEX_FOR_WAYPOINT_PLAYBACK

```c
// 0xC4988093EB9C438F
void _SET_LANE_INDEX_FOR_WAYPOINT_PLAYBACK(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90130",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LANE_INDEX_FOR_WAYPOINT_PLAYBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int) -> vehicle task 0x1d0 (144a98810, the task 0x545A writes) +0x5cc = value; called with 0 next to 0x9C07(veh, 0) and _SET_LAW_IGNORE_VEHICLE(veh, 1); sorts below SET_LAW_; the model's estimate"
}
```
