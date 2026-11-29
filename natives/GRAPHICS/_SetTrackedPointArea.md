---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_TRACKED_POINT_AREA

```c
// 0xDDEAD1843B42BA2C
void _SET_TRACKED_POINT_AREA(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C166C0",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(tracked point, script area id): FUN_141bbd1e0; the first arg is the id from CREATE_TRACKED_POINT (read with IS_TRACKED_POINT_VISIBLE), the second always comes from VI_GET_SCRIPT_AREA_BY_NAME (0x2C024B66) or _GET_SCRIPT_AREA_FROM_NAME_HASH; sorts just before SET_TRACKED_POINT_INFO"
}
```
