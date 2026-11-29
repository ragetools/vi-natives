---
ns: UNKNOWN
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCENARIO_POINT_ARRAY_FROM_ENTITY

```c
// 0x100615D94FDC6AED
int _GET_SCENARIO_POINT_ARRAY_FROM_ENTITY(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445EE50",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, &array) -> count: 144483500 allocates a script array and fills it with the scenario points attached to the entity; scripts loop it with TASK_USE_SCENARIO_POINT and _SET_SCENARIO_POINT_FLAG; wording forced below _GET_SCENARIO_POINT_DIRECTION"
}
```
