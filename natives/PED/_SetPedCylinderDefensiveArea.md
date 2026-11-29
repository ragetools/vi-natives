---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_CYLINDER_DEFENSIVE_AREA

```c
// 0x82DFA1E171C31EAE
void _SET_PED_CYLINDER_DEFENSIVE_AREA(Entity p0, Vector3 p1, float p2, float p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03CD7EE0",
 "calls": 324,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "CPed, vector, float radius, float height, 3 bools: FUN_1427865c0 on defensive areas (+0x1B70) builds extent (r, r, height*0.5) via FUN_142780d00, then the same FUN_1418f83c0/FUN_1418f83e0 tail as SET_PED_SPHERE_DEFENSIVE_AREA (which calls FUN_141c3c7e0 with one radius); bracket SET_PED_COMBAT_RANGE..SET_PED_DEFENSIVE_AREA_DIRECTION"
}
```
