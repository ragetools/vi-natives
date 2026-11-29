---
ns: TASK
confidence: rage.tools estimate low
---
## _WAYPOINT_RECORDING_SET_TASK_FLAG

```c
// 0x6C780BC5BBF8C1C0
void _WAYPOINT_RECORDING_SET_TASK_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A97A90",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_WAYPOINT_RECORDING_SET_TASK_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) -> FUN_144a98090: finds the ped's running task of type 0xfc (thunk 0x144a980c0 via component FUN_144da10f0 +0x650) and writes byte +0x5f8; scripts call it right after TASK_FOLLOW_WAYPOINT_RECORDING_ADVANCED; handler follows WAYPOINT_RECORDING_GET_SPEED_AT_POINT at the end of the run; flag meaning not read"
}
```
