---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PRIMARY_COUNTDOWN_VISIBLE

```c
// 0xAFF208DDC8B4C431
void _SET_MISSION_HUD_PRIMARY_COUNTDOWN_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDD40",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PRIMARY_COUNTDOWN_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x199; script mirror f_98, always set together with _SET_MISSION_HUD_SHOW_TIMER in HUD mode cases 1..3; meaning guessed"
}
```
