---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _UPDATE_PED_TASK_TARGET_ENTITY

```c
// 0x7E9A4699512D1E93
void _UPDATE_PED_TASK_TARGET_ENTITY(Ped p0, Entity target);
```

## Parameters
* **p0**:
* **target**:

## Research
```json
{
 "rva": "0x044CBC70",
 "calls": 35,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Same body as 0x2348 but stores an entity in the target struct (helper shared with TASK_GO_STRAIGHT_TO_COORD); scripts pass the player or a ped before TASK_STAY_IN_COVER/combat setup | blind second reading: _UPDATE_PED_COMBAT_TARGET_ENTITY"
}
```
