---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _TASK_WANDER_IN_SCRIPT_AREA

```c
// 0xDC0D9CA87A56EFA0
void _TASK_WANDER_IN_SCRIPT_AREA(Entity p0, int p1, float p2, float p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044CA6A0",
 "calls": 37,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(ped, script area, float, float, bool) -> FUN_1444d5390: resolves the area through FUN_144f1f810 (scripts pass VI_GET_SCRIPT_AREA_BY_NAME results) and gives script task 0xf9, the same as TASK_WANDER_IN_VOLUME; sorts between TASK_WANDER_IN_AREA and TASK_WANDER_IN_VOLUME"
}
```
