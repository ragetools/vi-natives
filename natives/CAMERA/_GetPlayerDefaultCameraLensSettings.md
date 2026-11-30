---
ns: CAMERA
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PLAYER_DEFAULT_CAMERA_LENS_SETTINGS

```c
// 0xB012E921F1238E28
BOOL _GET_PLAYER_DEFAULT_CAMERA_LENS_SETTINGS(Any* outSettings);
```

## Parameters
* **outSettings**:

## Return value

## Research
```json
{
 "rva": "0x04500C10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "same camera object DAT_1498c14c8; if its +0x2d0 component is of class 0x12fb39d9 copies 5 qwords +0x3d0..+0x3f0 and returns true; gamemodes uses it as the fallback beside GET_FINAL_RENDERED_CAM_FOV | third blind reading agrees: _GET_PLAYER_DEVICE_CAMERA_LENS_SETTINGS"
}
```
