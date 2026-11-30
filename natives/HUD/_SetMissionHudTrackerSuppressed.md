---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_SUPPRESSED

```c
// 0xE315A1D13DBC3C79
void _SET_MISSION_HUD_TRACKER_SUPPRESSED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE1F0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_SUPPRESSED",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x1a3; script mirror f_E8; setting it makes the script set the inverse into 0xE0C9 and related flags; meaning guessed"
}
```
