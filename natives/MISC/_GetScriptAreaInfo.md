---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCRIPT_AREA_INFO

```c
// 0x709FD3E754324D2A
BOOL _GET_SCRIPT_AREA_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x02F1F550",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(area id, &out) -> bool; 1414a4a10 finds the area, 1414a4930 copies its centre (record +0x10, else shape vfunc +0x20, the centre per MAPS) and fields +0x20..+0x38 into out; callers then pass the same id to _GET_SCRIPT_AREA_NAME_HASH"
}
```
