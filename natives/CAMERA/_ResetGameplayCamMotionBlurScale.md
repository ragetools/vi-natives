---
ns: CAMERA
aliases: ["_RESET_HD_AREA"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_GAMEPLAY_CAM_MOTION_BLUR_SCALE

```c
// 0xD833AF431F2687E4
void _RESET_GAMEPLAY_CAM_MOTION_BLUR_SCALE();
```

## Research
```json
{
 "rva": "0x03C11DE0",
 "calls": 4,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No args: writes 1.0 (clamped to >= 0.01) into the global float 146b531dc. Called from a script task's end method whose update method calls SET_GAMEPLAY_CAM_MAX_MOTION_BLUR_STRENGTH_THIS_UPDATE, and in mission cleanups; the scaled value is guessed. | blind second reading: _RESET_GAMEPLAY_CAM_MOTION_BLUR_STRENGTH"
}
```
