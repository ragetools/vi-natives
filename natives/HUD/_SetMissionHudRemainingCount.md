---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_REMAINING_COUNT

```c
// 0xAC9301077972357B
void _SET_MISSION_HUD_REMAINING_COUNT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDED0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_REMAINING_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x178; script mirror f_B0 copied from the tracked block f_B0, followed by a check of that block's float/count; meaning guessed"
}
```
