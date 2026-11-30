---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PRIMARY_DISTANCE_VISIBLE

```c
// 0x857775369522F3A0
void _SET_MISSION_HUD_PRIMARY_DISTANCE_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDD90",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PRIMARY_DISTANCE_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x1a1; script mirror f_78, set 1 after tracker active when the tracked block has a nonzero float and count > 0, 0 on teardown; meaning guessed"
}
```
