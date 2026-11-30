---
ns: CAMERA
aliases: ["_GET_PLAYER_DEFAULT_CAMERA_DATA"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_DEFAULT_CAMERA_FILTER_SETTINGS

```c
// 0x27CA06ED6F004954
BOOL _GET_PLAYER_DEFAULT_CAMERA_FILTER_SETTINGS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500BB0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "CAMERA::_GET_PLAYER_DEFAULT_CAMERA_FILTER_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "reads camera object DAT_1498c14c8 (camera-manager subsystem: IS_GAMEPLAY_CAM_RENDERING, IS_SCREEN_FADED_IN) via FUN_1432237e0: 8 floats +0x390.. blended toward +0x3b0.. by +0x414; returns flag bit +0x435&8; gamemodes camera code edits the copy"
}
```
