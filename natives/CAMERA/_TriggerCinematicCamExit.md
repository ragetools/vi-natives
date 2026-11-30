---
ns: CAMERA
confidence: rage.tools estimate low
---
## _TRIGGER_CINEMATIC_CAM_EXIT

```c
// 0x2C3F3E766539A5C9
void _TRIGGER_CINEMATIC_CAM_EXIT();
```

## Research
```json
{
 "rva": "0x03CD9730",
 "calls": 33,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "CAMERA::_TRIGGER_CINEMATIC_CAM_EXIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(): 0x143cdbc40 calls vfunc +0x48 of the camera singleton 0x144e76200 (also reached by IS_CINEMATIC_CAM_RENDERING/_SHAKING); 33 scripts call it only when IS_CINEMATIC_CAM_RENDERING is true."
}
```
