---
ns: CAMERA
aliases: ["_SET_CAM_DOF_PARAMS", "_SET_DOF_PARAMS_FOR_CAM"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_CUSTOM_CAM_DOF_PARAMS

```c
// 0x0B0E404D1B486BA1
void _SET_CUSTOM_CAM_DOF_PARAMS(Cam cam, Any* params);
```

## Parameters
* **cam**:
* **params**:

## Research
```json
{
 "rva": "0x03CD6B10",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Validates cam id (SharedBy51_DetachCam), copies {int, floats, bytes} from the script struct into the cam's DOF block +0x280 (FUN_144164ce0); dump calls it _SET_CAM_DOF_PARAMS (out of window), paired with _CLEAR_CAM_DOF_PARAMS.",
 "estimate": "CAMERA::_SET_DOF_PARAMS_FOR_CAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (cam, struct*) -> FUN_141dd2290 checks the cam id, copies {int, floats, bytes} into a camera command (FUN_144164ce0); the script struct holds 0.5, 256, 35, 80, 50 next to _SET_CAM_FOCUS_DISTANCE (meditationminigame); SET_CAM_* sorts before SET_COMBAT_FLOAT, so the estimate _SET_CAM_DOF_PARAMS is out of order"
}
```
