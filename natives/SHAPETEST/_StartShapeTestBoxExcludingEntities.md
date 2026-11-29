---
ns: SHAPETEST
confidence: rage.tools exe-behaviour-medium
---
## _START_SHAPE_TEST_BOX_EXCLUDING_ENTITIES

```c
// 0x50842C300C43409C
int _START_SHAPE_TEST_BOX_EXCLUDING_ENTITIES(Vector3 p0, Vector3 p1, Vector3 p2, Any* p3, int p4, int p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x04463000",
 "calls": 16,
 "arg_cells": 10,
 "return_cells": 1,
 "evidence": "(pos, dims, rot, entity array, rot order, flags, options) -> handle: 145e51960 builds a box probe (dims clamped to 0.01) and walks the array (+0xc count); scripts pass the player ped and the object itself; BOX_ sorts just before START_SHAPE_TEST_BOX"
}
```
