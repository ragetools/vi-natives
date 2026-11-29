---
ns: CAMERA
confidence: rage.tools estimate low
---
## _IS_VEHICLE_CAM_RENDERING

```c
// 0x7989721DEFD1FBB7
BOOL _IS_VEHICLE_CAM_RENDERING();
```

## Return value

## Research
```json
{
 "rva": "0x03CD4BE0",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "CAMERA::_IS_VEHICLE_CAM_RENDERING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14510c660(0): a camera from FUN_14510c780 is rendering and its flags +0x132 bits 4/8 are clear; scripts use it in place of IS_CAM_RENDERING(cam) when no scripted cam is set; which camera is not identified; sorts before _LOAD_CAMERA_DATA_DICT"
}
```
