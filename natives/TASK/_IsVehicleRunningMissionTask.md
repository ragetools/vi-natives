---
ns: TASK
aliases: ["_IS_VEHICLE_RUNNING_TASK"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_VEHICLE_RUNNING_MISSION_TASK

```c
// 0xA6F550B006AEC831
BOOL _IS_VEHICLE_RUNNING_MISSION_TASK(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A660",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Vehicle task component 144fe39f0 +0x78 tree contains task type 0x1df (144eb7510); scripts clear vehicle tasks when this or _IS_VEHICLE_RUNNING_SCRIPT_TASK holds and re-task the vehicle when false. | third blind reading agrees: _IS_VEHICLE_RUNNING_GOTO_TASK"
}
```
