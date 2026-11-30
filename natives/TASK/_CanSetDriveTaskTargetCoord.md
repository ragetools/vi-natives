---
ns: TASK
aliases: ["_0xDDA4BF37298E2A5D"]
confidence: rage.tools estimate low
---
## _CAN_SET_DRIVE_TASK_TARGET_COORD

```c
// 0xDDA4BF37298E2A5D
BOOL _CAN_SET_DRIVE_TASK_TARGET_COORD(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0190",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_CAN_SET_DRIVE_TASK_TARGET_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4420: vehicle task 0x1DD in state 6 ((+0xd0 & 0x1fc0000)==0x180000) with +0x320 bit 0 clear; story then calls _SET_DRIVE_TASK_TARGET_COORD on the vehicle"
}
```
