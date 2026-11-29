---
ns: TASK
aliases: ["TASK_SHOOT_WITH_WEAPON"]
confidence: rage.tools exe-behaviour
---
## _TASK_USE_WEAPON

```c
// 0xD675188DF7556A17
void _TASK_USE_WEAPON(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C8CF0",
 "calls": 528,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "the handler (via 1444dbe60) starts script task 0xc7 (MOV R8D,0xc7; CALL 141a5f680); the GTA VI parser schema ScriptTaskTypes 0xc7 is 0xE13DE5AE = case-kept joaat of SCRIPT_TASK_USE_WEAPON, sorting between USE_WALKIE_TALKIE and VEHICLE_AIM_AT_COORD; the handler sits after TASK_USE_SCHEDULE, where the earlier listing name TASK_SHOOT_WITH_WEAPON cannot sort"
}
```
