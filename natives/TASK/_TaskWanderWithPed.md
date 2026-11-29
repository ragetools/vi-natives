---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_WANDER_WITH_PED

```c
// 0x315D07B534D88A3C
void _TASK_WANDER_WITH_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CA8A0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, ped) -> 1444d4a90 with fixed defaults (1, -1.0, 1.5, 2.0, 0) into the converse builder 1444d4b10 (script task 0x3c); TASK_WANDER_AND_CONVERSE_WITH_PED's handler makes the same call, the FOLLOW_..._CONVERSE natives call 1444d4b10 directly; sorts after TASK_WANDER_SWIM; one call with two tag peds"
}
```
