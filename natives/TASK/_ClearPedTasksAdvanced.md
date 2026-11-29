---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PED_TASKS_ADVANCED

```c
// 0x73B08EDD443F0130
void _CLEAR_PED_TASKS_ADVANCED(Entity p0, BOOL p1, BOOL p2, BOOL p3, BOOL p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x044BD540",
 "calls": 61,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "FUN_1444f74c0(ped, b, b, b, b) is CLEAR_PED_TASKS' core: CLEAR_PED_TASKS (0x44bd630) calls it as (ped, b, 1, 1, 1); this one passes every option (move-blend reset on +0x14b0 of FUN_144d9f7c0, FUN_141c97ae0(-1)), cell 3 unused; sorts CLEAR_PED_SECONDARY_TASK < it < CLEAR_PED_TASKS_IMMEDIATELY"
}
```
