---
ns: TASK
aliases: ["_TASK_USE_SCRIPTED_DYNAMIC_SCHEDULE"]
confidence: rage.tools exe-behaviour
---
## _TASK_USE_SCHEDULE_SET

```c
// 0x7BB997E1B75ED3F8
void _TASK_USE_SCHEDULE_SET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C8C30",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "the handler starts script task 0xc5; ScriptTaskTypes 0xc5 is 0x5BB77759 = case-kept joaat of SCRIPT_TASK_USE_SCHEDULE_SET, sorting between USE_SCHEDULE and USE_WALKIE_TALKIE; native order puts SCHEDULE_SET before SCHEDULE, as the handlers sit"
}
```
