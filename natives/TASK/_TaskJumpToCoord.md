---
ns: TASK
aliases: ["_TASK_JUMP_2"]
confidence: rage.tools exe-ghidra-medium
---
## _TASK_JUMP_TO_COORD

```c
// 0xEC828DAB6EF7CEFC
void _TASK_JUMP_TO_COORD(Ped p0, Vector3 p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C6E60",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(ped, vector, entity) -> FUN_1444e34f0 builds the jump task TASK_JUMP builds, sets +0x10c = 1 and the target coord at +0x110, optional entity; the script jumps the ped to a point ahead of it; sorts after TASK_INVESTIGATE and before TASK_JUMP"
}
```
