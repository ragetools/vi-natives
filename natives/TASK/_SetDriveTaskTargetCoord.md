---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _SET_DRIVE_TASK_TARGET_COORD

```c
// 0x4CA70A8B038A94FB
void _SET_DRIVE_TASK_TARGET_COORD(Vehicle p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2E90",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle, vector) -> FUN_1444eeeb0: vehicle component 0x2c (FUN_144fe39f0) +0x78, FUN_1408a3b20(..,0x1dd) finds vehicle task 0x1dd, FUN_1452fe170 writes the coord and bit 0 of +0x320 is set; scripts call it after a drive task with a new target (the player's coords); sorts after SET_DRIVE_TASK_MAX_CRUISE_SPEED"
}
```
