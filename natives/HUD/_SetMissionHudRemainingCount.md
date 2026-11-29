---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_REMAINING_COUNT

```c
// 0xAC9301077972357B
void _SET_MISSION_HUD_REMAINING_COUNT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDED0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_REMAINING_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): gated setter -> FUN_142396580 writes int +0x170; script mirror f_B0 = tracked block f_B0, followed by a check of that block's float/count before toggling 0x8577; sorts between PROGRESS_VISIBLE and SHOW_TIMER; meaning guessed"
}
```
