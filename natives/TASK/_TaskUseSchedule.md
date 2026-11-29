---
ns: TASK
aliases: ["_TASK_USE_SCRIPTED_DYNAMIC_BEHAVIOUR"]
confidence: rage.tools exe-behaviour
---
## _TASK_USE_SCHEDULE

```c
// 0x71D00491649F6893
void _TASK_USE_SCHEDULE(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044C8C90",
 "calls": 776,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "the handler starts script task 0xc4 (R8D to the task starter 141a5f680); the GTA VI parser schema ScriptTaskTypes value 0xc4 is the hash 0x63F1FE5E = case-kept joaat of SCRIPT_TASK_USE_SCHEDULE, which sorts between its named neighbours USE_SCENARIO_POINT and USE_WALKIE_TALKIE"
}
```
