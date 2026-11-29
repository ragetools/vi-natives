---
ns: MOBILE
confidence: rage.tools estimate low
---
## _CELL_CAM_DEACTIVATE_FOR_PED

```c
// 0x9969DAA0EF7B46F3
void _CELL_CAM_DEACTIVATE_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C12780",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MOBILE::_CELL_CAM_DEACTIVATE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> 1424bc700: writes 0 to the ped blackboard (144e6ea40/144e6e9f0, 1404b8950) under key DAT_1476139b8 (registered by 145a41b30 beside the phone data 1476139c0/c8); gamemodes calls it when its option count reaches 0 and on cleanup before _CLEAR_PLAYER_FACIAL_MOOD; must sort after 0x6B35 and before 0x765B/0xFCE6/_CREATE_MOBILE_PHONE_FOR_PED"
}
```
