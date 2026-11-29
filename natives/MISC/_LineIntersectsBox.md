---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _LINE_INTERSECTS_BOX

```c
// 0xEC2A81094EF254A1
BOOL _LINE_INTERSECTS_BOX(Vector3 p0, Vector3 p1, Vector3 p2, Vector3 p3, Vector3 p4, Entity p5, Any* p6, BOOL p7, int p8);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:

## Return value

## Research
```json
{
 "rva": "0x03E8E2E0",
 "calls": 1,
 "arg_cells": 15,
 "return_cells": 1,
 "evidence": "15 cells: builds a box from a centre, a rotation (141b3aea0) and half extents (size * 0.5) and tests the segment against its faces with the triangle test 143e9a780 (0x2021's core); sorts before _LINE_INTERSECTS_CAPSULE, the next handler"
}
```
