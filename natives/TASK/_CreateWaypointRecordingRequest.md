---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _CREATE_WAYPOINT_RECORDING_REQUEST

```c
// 0xADD7AE02C8476ACD
Any _CREATE_WAYPOINT_RECORDING_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02E0FE20",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> script object from typed pool 0x147c74850 binding fields 0xfaf96c37/0xc5177966; scripts create it right after TASK.REQUEST_WAYPOINT_RECORDING; follows _CREATE_WAYPOINT_RECORDING_PLAYBACK | third blind reading agrees: _CREATE_WAYPOINT_RECORDING_ROUTE"
}
```
