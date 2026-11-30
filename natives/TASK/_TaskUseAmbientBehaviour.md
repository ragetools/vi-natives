---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_USE_AMBIENT_BEHAVIOUR

```c
// 0x5A6D974A56FD1096
void _TASK_USE_AMBIENT_BEHAVIOUR(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C8940",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_1444dd300: script task 4, reaches callees of TASK_USE_SCENARIO_POINT and TASK_WANDER_IN_AREA; scripts call it after CLEAR_PED_TASKS on story peds to release them to ambient behaviour | third blind reading agrees: _TASK_USE_AMBIENT_SCENARIOS"
}
```
