---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH

```c
// 0x95941094E5DD8264
void _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH();
```

## Research
```json
{
 "rva": "0x03CD6210",
 "calls": 355,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "no args; FUN_141b43d40(0,0) reads current heading/pitch, sets relative heading (wrapped by fmod 2pi) and relative pitch with 0 offsets into the gameplay cam (DAT_149a627xx), then updates the camera; scripts call it after RENDER_SCRIPT_CAMS(false)/DESTROY_CAM, the spot of GTA V SET_GAMEPLAY_CAM_RELATIVE_HEADING(0)+PITCH(0)"
}
```
