---
ns: SHAPETEST
confidence: rage.tools exe-behaviour-medium
---
## _SET_SHAPE_TEST_TIMEOUT

```c
// 0xBFA8E3D1FB55A635
BOOL _SET_SHAPE_TEST_TIMEOUT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04462980",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(shape test handle, int) -> bool: 1429e79b0 finds the test (141aba320) and stores the int at +0x48, returns found; the one script passes the START_SHAPE_TEST_SWEPT_SPHERE result and 120; bracket SET_SCENARIO_POINT_..SET_STREAMING, field meaning rests on that call"
}
```
