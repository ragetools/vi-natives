---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL

```c
// 0x2BD60A8B614B9930
void _SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE1A0",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x188 and bool +0x194 = (value != 0); scripts compute a 0..3 level via a switch, then set meter visible (level > 0) and the number"
}
```
