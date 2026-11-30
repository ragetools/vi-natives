---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_PROMPT_VISIBLE

```c
// 0xFACDF60F3AFA851B
void _SET_MISSION_HUD_TRACKER_PROMPT_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE100",
 "calls": 26,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_PROMPT_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x192; cleared after the tracker block and on reset, 26 sites; a getter reads the same byte; element guessed"
}
```
