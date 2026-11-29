---
ns: HUD
aliases: ["OPEN_REPORTUGC_MENU"]
confidence: rage.tools exe-behaviour-medium
---
## _RELEASE_MISSION_HUD

```c
// 0x450048896ACC781D
void _RELEASE_MISSION_HUD();
```

## Research
```json
{
 "rva": "0x044CC2B0",
 "calls": 62,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): FUN_1422de580(DAT_149e24de0, 0): if the HUD source is held (+0x1bc==1) by owner slot 0 (+0x1b8), closes it (FUN_1422f3700 via DAT_149e24da8) and resets +0x1b8=-1, +0x1bc=0; every per-field setter of the 0x44cd5a0 run checks the same two fields; scripts call it on teardown right before _DATABINDING_UNREGISTER_OBJECT of their HUD data object; acquire side is 0x97EEEEFD6783B02A (FUN_1422de4a0); n",
 "scripthook_vi_guess": "OPEN_REPORTUGC_MENU",
 "scripthook_vi_confidence": "inferred-medium"
}
```
