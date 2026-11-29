---
ns: HUD
confidence: rage.tools estimate low
---
## _SHOW_HUD_PROGRESS_COMPLETE

```c
// 0xB8FF9C2BD602D457
void _SHOW_HUD_PROGRESS_COMPLETE();
```

## Research
```json
{
 "rva": "0x044C4090",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_SHOW_HUD_PROGRESS_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_1444ed500: broadcasts message type 3 with value 1 on bus DAT_149e24ba0 (FUN_1458fb060); one call once a held progress has stayed past 0.9 for 500 ms; meaning a guess; sorts after SET_WAYPOINT_OFF"
}
```
