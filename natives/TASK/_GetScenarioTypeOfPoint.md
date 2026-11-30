---
ns: TASK
aliases: ["_GET_SCENARIO_POINT_TYPE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_SCENARIO_TYPE_OF_POINT

```c
// 0x5197855056DBAF4A
Hash _GET_SCENARIO_TYPE_OF_POINT(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x0445F260",
 "calls": 146,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(point) -> type hash: 145b55100 finds the point in 14ab5d000, takes type index +0x4c and returns the type info hash (default 0x6C8555B7); scripts compare it to type hashes. _GET_SCENARIO_POINT_TYPE sorts before GET_SCENARIO_POINTS_IN_AREA, outside the window; TYPE_OF_POINT keeps the order."
}
```
