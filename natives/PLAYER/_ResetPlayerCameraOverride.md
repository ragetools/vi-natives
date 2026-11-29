---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_CAMERA_OVERRIDE

```c
// 0xEB7F0F5F5731E5B8
void _RESET_PLAYER_CAMERA_OVERRIDE();
```

## Research
```json
{
 "rva": "0x04505B70",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_CAMERA_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: FUN_144512f20 clears byte +4 of the local player component +0x10a0 sub-object +0x46d0 (FUN_144510e60); scripts call it while tearing down script cameras (SET_CAM_ACTIVE, RENDER_SCRIPT_CAMS, DESTROY_CAM); field meaning guessed"
}
```
