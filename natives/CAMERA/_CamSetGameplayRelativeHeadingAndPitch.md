---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _CAM_SET_GAMEPLAY_RELATIVE_HEADING_AND_PITCH

```c
// 0x9DE5429C2D9AB686
void _CAM_SET_GAMEPLAY_RELATIVE_HEADING_AND_PITCH(float p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CCDBD0",
 "calls": 53,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143ceaba0 -> 14422ce20(x, z) heading (14422ce70 wraps x by sign) and 14422cfc0(y, z); scripts call (GET_GAMEPLAY_CAM_RELATIVE_HEADING()+0.3, GET_GAMEPLAY_CAM_RELATIVE_PITCH()-0.3, 0) and (-2.81, -0.19, 1.0); z is a shared rate; bracket ATTACH_CAM_TO_PED_BONE..CHAL forces the CAM_ prefix"
}
```
