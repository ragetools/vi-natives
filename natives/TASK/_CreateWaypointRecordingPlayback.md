---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_WAYPOINT_RECORDING_PLAYBACK

```c
// 0xCB8C91AA3CBCB939
Any _CREATE_WAYPOINT_RECORDING_PLAYBACK(Entity p0, int p1, int p2, int p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x02E0FDB0",
 "calls": 30,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(vehicle, recording hash, flags, int, int) -> script object from pool 0x147c80520 (142e12160); scripts clear vehicle tasks, create it, then type.Method_9(obj) to start it and set driving flags with 0x1F53"
}
```
