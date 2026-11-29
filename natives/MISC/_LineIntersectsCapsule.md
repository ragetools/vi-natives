---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _LINE_INTERSECTS_CAPSULE

```c
// 0x1CCE7A09C5E0E660
BOOL _LINE_INTERSECTS_CAPSULE(Vector3 p0, Vector3 p1, float p2, float p3, Vector3 p4, Vector3 p5, Entity p6, Any* p7, BOOL p8, int p9);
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
* **p9**:

## Return value

## Research
```json
{
 "rva": "0x03E8E3B0",
 "calls": 23,
 "arg_cells": 15,
 "return_cells": 1,
 "evidence": "(centre v3, rotation v3, halfLength, radius, lineStart v3, lineEnd v3, &hitPos, &p7, &fraction, BOOL clamp, int) -> bool: 141b3aea0 builds a matrix, capsule ends = centre +/- axis*halfLength, 14002ba70 segment-capsule test, hit = start + t*(end-start), fraction clamped to 0..1 when the flag is set; scripts pass 2.0 and 1.71 with navmesh waypoints; between the ITEMDATABASE block and LOG10"
}
```
