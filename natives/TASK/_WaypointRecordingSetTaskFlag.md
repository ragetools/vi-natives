---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _WAYPOINT_RECORDING_SET_TASK_FLAG

```c
// 0x6C780BC5BBF8C1C0
void _WAYPOINT_RECORDING_SET_TASK_FLAG(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A97A90",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Finds the ped's waypoint task (shared with WAYPOINT_PLAYBACK_PAUSE/RESUME) and writes byte +0x5f8; scripts call (ped,1) then (ped,0) around waypoint tasks. Follows WAYPOINT_RECORDING_GET_SPEED_AT_POINT. | third blind reading agrees: _WAYPOINT_RECORDING_SET_PLAYBACK_FLAG"
}
```
