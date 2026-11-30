---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_RANGE

```c
// 0x3588A5F8928F688C
void _SET_MISSION_HUD_TRACKER_RANGE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE150",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x16c; called right after 0x2BD6 with p0.f_40 / f_4C in the other tracker modes; meaning guessed"
}
```
