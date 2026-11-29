---
ns: HUD
confidence: rage.tools estimate low
---
## _CLEAR_ALL_UI_STATES

```c
// 0xBAD6704308D2C74C
void _CLEAR_ALL_UI_STATES();
```

## Research
```json
{
 "rva": "0x044BC7E0",
 "calls": 55,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_CLEAR_ALL_UI_STATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1444f85c0: manager DAT_149e24df0, vfunc +0x90 on its +8 object, no args; called right before 0x5759/B344/21A8 when a screen is rebuilt; sorts before CLEAR_GPS_PLAYER_WAYPOINT"
}
```
