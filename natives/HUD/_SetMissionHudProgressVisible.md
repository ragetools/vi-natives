---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PROGRESS_VISIBLE

```c
// 0x5CDF5DE5F3CFF660
void _SET_MISSION_HUD_PROGRESS_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDE80",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PROGRESS_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x196; script mirror f_AE, cleared with the tracker flags and _SET_MISSION_HUD_SHOW_TIMER on reset; meaning guessed"
}
```
