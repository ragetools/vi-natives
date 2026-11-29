---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _ADD_TRAIL_DECAL_INFO

```c
// 0x4867B623E50FD1C3
void _ADD_TRAIL_DECAL_INFO(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05040",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(pos, float): 143c37c30 -> 1439d2580 scales the alpha of the trail colour DAT_14ab839e0 by the float and adds a decal point (140b6df90, trail state 14ab839d0); 2FC2 (shipped ADD_PETROL_TRAIL_DECAL_INFO, misplaced before ADD_OWNED_EXPLOSION) calls the same function; bracket ADD_SHOCKING_EVENT_FOR_ENTITY..ADD_VEG_MODIFIER_SPHERE"
}
```
