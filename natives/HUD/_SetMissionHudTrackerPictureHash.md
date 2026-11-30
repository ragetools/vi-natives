---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_PICTURE_HASH

```c
// 0xBE8B351153531D78
void _SET_MISSION_HUD_TRACKER_PICTURE_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE0B0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_PICTURE_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x14c; scripts pass texture-like hash 0x32332D59 just before the tracker signal level (0x2BD6)"
}
```
