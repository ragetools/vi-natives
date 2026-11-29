---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_SCRIPT_AREA_COORDS

```c
// 0xBB4A9EAB2204A5D7
void _SET_SCRIPT_AREA_COORDS(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A7B0",
 "calls": 177,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "no bracket; 0x143c1cb30: area=0x1413975d0(id), shape area+0x18 vfunc +0x28(vector), then 0x140f139d0 refresh; same shape object as 0x0EC7 (point test); called (GET_SCRIPT_AREA_BY_NAME(h), GET_ENTITY_COORDS(PLAYER_PED_ID))"
}
```
