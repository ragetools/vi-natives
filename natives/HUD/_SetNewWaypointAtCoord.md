---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _SET_NEW_WAYPOINT_AT_COORD

```c
// 0x43D5F41AED047FF0
void _SET_NEW_WAYPOINT_AT_COORD(float p0, float p1, float p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C3730",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(x, y, z, int) -> FUN_1444edda0: with the local player's GPS component (FUN_145542460 on DAT_14ab56e38 via FUN_144da6540) sends a route event (vtable 0x146625d80, FUN_1428251f0), otherwise FUN_1422e06e0 on the waypoint manager FUN_140d8a760; scripts pass coords from header data; GTA V SET_NEW_WAYPOINT takes 2 floats, here 4 cells"
}
```
