---
ns: TASK
aliases: ["_GET_SCENARIO_POINT_HEADING"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCENARIO_POINT_DIRECTION

```c
// 0xB4557A3C46C158E7
float _GET_SCENARIO_POINT_DIRECTION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445EFB0",
 "calls": 51,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(point, bool) -> float: point from registry 14ab5d000 (14074a300); the bool picks 14075e560 (world) else 145456fd0(+0xc); used beside the point coords for TASK_START_SCENARIO_AT_POSITION; RDR GET_SCENARIO_POINT_HEADING fits too but must sort before 1682 = GET_SCENARIO_POINT_ENTITY"
}
```
