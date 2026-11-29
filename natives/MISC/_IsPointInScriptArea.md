---
ns: MISC
aliases: ["VI_IS_POINT_IN_AREA"]
confidence: rage.tools exe-behaviour-medium
---
## _IS_POINT_IN_SCRIPT_AREA

```c
// 0x0EC7D28323E8FF56
BOOL _IS_POINT_IN_SCRIPT_AREA(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19FE0",
 "calls": 3483,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "no bracket; helper 0x143c1e2f0: obj=id lookup 0x144f1f810 (=0x1413975d0, table 0x14ab5d228), shape obj+0x18, vfunc +0x40(point) -> bool; 3483 calls as (_0x2C024B662D58A645 VI_GET_SCRIPT_AREA_BY_NAME(h), GET_ENTITY_COORDS(...))",
 "scripthook_vi_guess": "VI_IS_POINT_IN_AREA",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
