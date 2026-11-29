---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_OR_ADD_SCENARIO_POINT

```c
// 0xFA02F38E107861D7
BOOL _TAG_GET_OR_ADD_SCENARIO_POINT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04467100",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(tag, scope) -> bool: 144474300 -> 142a00f00, a find-or-add that reads the scenario point table +0x130a0/+0x130a8; between shipped _TAG_GET_OR_ADD_PROP and 0x1970 (TRAIN), as the family runs in alphabetical type order"
}
```
