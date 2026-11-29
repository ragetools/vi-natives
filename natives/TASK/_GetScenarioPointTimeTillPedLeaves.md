---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCENARIO_POINT_TIME_TILL_PED_LEAVES

```c
// 0x4A471F8B5A8B1353
float _GET_SCENARIO_POINT_TIME_TILL_PED_LEAVES(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445F110",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(point) -> float from the point's type-8 or type-5 extension (14135a9e0); the only reader adds it to GET_GAME_TIMER as a deadline once the ped is using the point, so it is a time in ms; RDR GET_SCENARIO_POINT_RADIUS also sorts here but the value is a duration"
}
```
