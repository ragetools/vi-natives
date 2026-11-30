---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_OBJECTIVE_VISIBLE

```c
// 0xCFD6BFD1A35A78BB
void _SET_MISSION_HUD_OBJECTIVE_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDBF0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_OBJECTIVE_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x1a4; scripts mirror f_D8, set 1 after activating a player context, 0 on teardown; element guessed"
}
```
