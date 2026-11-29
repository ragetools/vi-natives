---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_SHARK_CIRCLE_PED

```c
// 0x42DF04CF8F2D2B40
void _TASK_SHARK_CIRCLE_PED(Entity p0, Entity p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C8300",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(shark ped, target ped, float, float) -> FUN_1444de580, script task 0xad, directly after TASK_SHARK_CIRCLE_COORD's 0xac; the same float pair as TASK_SHARK_CIRCLE_COORD (1.1/6.0 here, 0.2/5.0 there); sorts after TASK_SHARK_CIRCLE_COORD"
}
```
