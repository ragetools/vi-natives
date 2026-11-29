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
 "estimate_evidence": "confidence:low: (int): gated setter -> FUN_142396400 writes int +0x168; always called right after _SET_MISSION_HUD_TRACKER_SIGNAL_LEVEL (0x2BD6) and _TRACKER_METER_VISIBLE (0x59C0), with the value chosen for that level or p0->f_40; meaning guessed"
}
```
