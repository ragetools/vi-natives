---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_DRIVE_TASK_FINISHED

```c
// 0xB3B4C0C5D125F2C1
BOOL _IS_DRIVE_TASK_FINISHED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFE40",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1444f4790: vehicle intelligence task 0x1E2; true when absent, or its state pair (+0x250/+0x254) is a finished state (2,5,6; state 5 also checks boat anchor) or it has no route; story ends a boat leg on it | third blind reading agrees: _IS_AI_DRIVE_TASK_FINISHED"
}
```
