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
 "estimate_evidence": "Calls the same gameplay-camera helpers as _CAM_SET_GAMEPLAY_RELATIVE_HEADING_AND_PITCH (0x14422ce20/cfc0) and writes camera state 0x149a627cc; scripts pass (0,0), (pi,0), (entity heading,0.5)."
}
```
