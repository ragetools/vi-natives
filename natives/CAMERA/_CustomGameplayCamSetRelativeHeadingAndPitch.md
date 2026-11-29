---
ns: CAMERA
confidence: rage.tools estimate low
---
## _CUSTOM_GAMEPLAY_CAM_SET_RELATIVE_HEADING_AND_PITCH

```c
// 0x19A22EB794602C16
void _CUSTOM_GAMEPLAY_CAM_SET_RELATIVE_HEADING_AND_PITCH(float p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD0020",
 "calls": 81,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "CAMERA::_CUSTOM_GAMEPLAY_CAM_SET_RELATIVE_HEADING_AND_PITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float, float): FUN_143ce3db0 calls FUN_14422ce20 then FUN_14422cfc0(p2, 0, 0), both thin wrappers over gameplay camera code (FUN_145200680); literals 3.1416, -0.7854, -0.18 are radians; used beside RENDER_SCRIPT_CAMS/SET_CAM_ACTIVE in switch scenes; the bracket CREATE_CAMERA_WITH_PARAMS..DESTROY_CAM leaves CU/DE words, the name is a guess"
}
```
