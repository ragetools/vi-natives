---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _BREACH_DOOR

```c
// 0x51410BD04F41FE3C
BOOL _BREACH_DOOR(Ped p0, int doorHash, int giveTask);
```

## Parameters
* **p0**:
* **doorHash**:
* **giveTask**:

## Return value

## Research
```json
{
 "rva": "0x044BCC50",
 "calls": 19,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "door looked up by hash (door registry shared with _GET_DOOR_FROM_HASH), door entity component; when p2==1 allocates a task from a pool and gives it to the ped; scripts call it inside OPEN_SEQUENCE_TASK before TASK_COMBAT_HATED_TARGETS | third blind reading agrees: _BREACH_DOOR"
}
```
