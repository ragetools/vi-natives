---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_SHARK_ATTACK_PED

```c
// 0x590A808DDABEEE4A
void _TASK_SHARK_ATTACK_PED(Entity p0, Entity p1, BOOL p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C81F0",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(shark ped, target ped, bool, float) -> FUN_1444de860, script task 0xae; TASK_SHARK_CIRCLE_COORD is 0xac and 0x42DF is 0xad; scripts send the shark (0xFA3CAE7F) at the player or another ped after circling; sorts before TASK_SHARK_CIRCLE_COORD, though its task number sorts after CIRCLE_PED"
}
```
