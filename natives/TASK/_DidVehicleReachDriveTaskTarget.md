---
ns: TASK
aliases: ["_0xCB6DC38CD04024A4"]
confidence: rage.tools estimate low
---
## _DID_VEHICLE_REACH_DRIVE_TASK_TARGET

```c
// 0xCB6DC38CD04024A4
BOOL _DID_VEHICLE_REACH_DRIVE_TASK_TARGET(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C01F0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_DID_VEHICLE_REACH_DRIVE_TASK_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f4380: vehicle task 0x1DD (the drive task 0xDDA4 reads) passed to state test FUN_144a19d20; story returns a finished code (8) or skips when it holds"
}
```
