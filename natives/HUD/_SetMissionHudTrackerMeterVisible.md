---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_METER_VISIBLE

```c
// 0x59C0A44CFA888289
void _SET_MISSION_HUD_TRACKER_METER_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE010",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_METER_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x193; scripts pass (level > 0) where the 0..3 level goes to 0x2BD6, cleared on HUD reset"
}
```
