---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_NUMBER

```c
// 0x878D83ABCF43CA9F
void _SET_MISSION_HUD_TRACKER_NUMBER(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE060",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_NUMBER",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x170; always called right after the tracker signal level (0x2BD6) and meter flag, with a value chosen by a switch or p0.f_40"
}
```
