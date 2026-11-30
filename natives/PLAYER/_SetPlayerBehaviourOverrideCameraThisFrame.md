---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_BEHAVIOUR_OVERRIDE_CAMERA_THIS_FRAME

```c
// 0x6BE770A989A03770
void _SET_PLAYER_BEHAVIOUR_OVERRIDE_CAMERA_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x04507C30",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_BEHAVIOUR_OVERRIDE_CAMERA_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144510ea0: local player record byte +5 |= 4, no arguments; scripts call it right before 0x54A7A9BEF9C3D1B2(mask, 1) when starting a script camera; noun a guess"
}
```
