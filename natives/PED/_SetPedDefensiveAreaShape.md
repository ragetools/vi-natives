---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_DEFENSIVE_AREA_SHAPE

```c
// 0xCC6FFA99B91E0EFC
void _SET_PED_DEFENSIVE_AREA_SHAPE(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CD8050",
 "calls": 440,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "CPed, int id, bool, bool: FUN_1418f8340 looks the id up in hashed table DAT_14ab5d228 (also used by ADD_AMBIENT_SPAWN_RESTRICTION and a run of unnamed natives at 0x3C18720) and installs it as primary/secondary defensive area (FUN_14121c9b0 on +0x1B70, same tail as the sphere setter); ids come from _0x2C024B662D58A645(hash); the kind of shape the table holds is not settled"
}
```
