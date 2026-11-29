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
 "estimate_evidence": "confidence:low: (): FUN_143cdbc40 calls vfunc +0x48 of singleton FUN_144e76200; scripts call it when IS_CINEMATIC_CAM_RENDERING is true; object and effect not confirmed; TRIGGER_ chosen to sort between TRANSLATE_ and TRY_"
}
```
