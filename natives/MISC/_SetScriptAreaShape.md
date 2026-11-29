---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _SET_SCRIPT_AREA_SHAPE

```c
// 0x14CD904C595AE9FD
BOOL _SET_SCRIPT_AREA_SHAPE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1A860",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143c1c570: area 1413975d0(id); 143c1c5d0(scriptShape,1), the shape converter _CREATE_SCRIPT_AREA uses, builds a shape; the old one at area+0x18 is destroyed (vfunc +0x18) and replaced, area refreshed; returns success; scripts fill the shape struct (position, scale from GET_VOLUME_SCALE)"
}
```
