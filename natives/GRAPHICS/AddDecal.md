---
ns: GRAPHICS
confidence: rage.tools exe-behaviour+list-signature-differs
---
## ADD_DECAL

```c
// 0xDB107A3FA834D989
int ADD_DECAL(int p0, Vector3 p1, Entity p2, Vector3 p3, float p4, float p5, float p6, float p7, float p8, float p9, float p10, float p11, BOOL p12, BOOL p13, BOOL p14, BOOL p15, BOOL p16);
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
* **p10**:
* **p11**:
* **p12**:
* **p13**:
* **p14**:
* **p15**:
* **p16**:

## Return value

## Research
```json
{
 "rva": "0x03C04540",
 "calls": 1,
 "arg_cells": 20,
 "return_cells": 1,
 "evidence": "(type, pos, dir, side, width, height, r, g, b, a, timeout, 4 bools) -> int: 143c38e20 -> 140b6e2c0, the GTA V ADD_DECAL signature with Vector3 cells; bracket _ADD_CHILD_GOAL_CONTEXT.._ADD_ENTITY_TAG holds no other list name that fits"
}
```
