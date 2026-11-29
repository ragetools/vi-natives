---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_HELI_WAYPOINT_PLAYBACK_SCALE

```c
// 0x1003CB0EF3DBFA1A
void _SET_HELI_WAYPOINT_PLAYBACK_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C32D0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_HELI_WAYPOINT_PLAYBACK_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> FUN_1444ee5c0: vehicle type +0xFA in {5,6} (heli/blimp), vehicle-AI task 0x1ff float +0x878; scripts pass 1.0f beside 0x004EEA92 (same task, +0x5f4), SET_VEHICLE_STEER_BIAS and SET_HELI_BLADES_SPEED on the same heli; sorts after SET_FORKLIFT_FORK_HEIGHT"
}
```
