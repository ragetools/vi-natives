---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _START_PTFX_LOOPED_ON_ENTITY

```c
// 0x5841BD5608DDAE5F
int _START_PTFX_LOOPED_ON_ENTITY(int p0, Entity p1, Vector3 p2, Vector3 p3, float p4, BOOL p5, BOOL p6, BOOL p7, BOOL p8, int p9);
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
 "rva": "0x03C16FD0",
 "calls": 53,
 "arg_cells": 13,
 "return_cells": 1,
 "evidence": "13 cells -> handle: (name, entity, offset, rot, scale, 3 axis bools, unused) like START_PARTICLE_FX_LOOPED_ON_ENTITY; same family and bracket as 98DF"
}
```
