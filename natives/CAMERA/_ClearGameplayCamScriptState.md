---
ns: CAMERA
aliases: ["ASSISTED_MOVEMENT_FLUSH_ROUTE"]
confidence: rage.tools estimate low
---
## _CLEAR_GAMEPLAY_CAM_SCRIPT_STATE

```c
// 0x94C7B901D0D198CD
void _CLEAR_GAMEPLAY_CAM_SCRIPT_STATE();
```

## Research
```json
{
 "rva": "0x03CCE2B0",
 "calls": 42,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "CAMERA::_CLEAR_GAMEPLAY_CAM_SCRIPT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea870 writes 0 to byte +0xd0 of the 0x2b95ea5e system (the object SET_FAR_DRAW_VEHICLES and SET_FOLLOW_PED_CAM_VIEW_MODE use). Scripts call it at scene teardown beside STOP_CODE_GAMEPLAY_HINT, SET_TIME_SCALE(1.0) and _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH."
}
```
