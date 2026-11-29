---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _LINE_INTERSECTS_TRIANGLE

```c
// 0x2021112D62335EEF
BOOL _LINE_INTERSECTS_TRIANGLE(Vector3 p0, Vector3 p1, Vector3 p2, Vector3 p3, Vector3 p4, Entity p5, BOOL p6, BOOL p7);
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

## Return value

## Research
```json
{
 "rva": "0x03E8E470",
 "calls": 6,
 "arg_cells": 14,
 "return_cells": 1,
 "evidence": "14 cells: three vertices, segment start and end, &hit point, &t, two bools; 1420cd340 ray-triangle test, rejects t outside 0..1 when the segment flag is set, writes start + t*(end-start); between _LINE_INTERSECTS_CAPSULE and LOG10"
}
```
